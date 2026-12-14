"""Offline desktop runtime: config storage, custom SQLite location, and Screen Lock hashing."""

import base64
import copy
import hashlib
import hmac
import json
import os
import secrets
import shutil
import sqlite3
import sys
import tempfile
import threading
import time
from pathlib import Path


PBKDF2_ITERATIONS = 310_000
_CONFIG_LOCK = threading.RLock()
_CONFIG_CACHE: dict | None = None
_CONFIG_CACHE_PATH = ''
_CONFIG_CACHE_MTIME = -1
_CONFIG_CACHE_SIZE = -1


def get_resource_base_dir() -> Path:
    """Returns PyInstaller bundle dir when frozen, otherwise project root."""
    if getattr(sys, 'frozen', False) and hasattr(sys, '_MEIPASS'):
        return Path(sys._MEIPASS)
    return Path(__file__).resolve().parent


def is_desktop_mode() -> bool:
    """True when launched via desktop_app.py or frozen Windows executable."""
    if getattr(sys, 'frozen', False):
        return True
    raw = os.environ.get('EXAM_TRACKER_DESKTOP', '').strip().lower()
    return raw in {'1', 'true', 'yes', 'on'}


def get_desktop_data_dir() -> Path:
    """Returns per-user AppData folder for desktop metadata and WebView profile."""
    override = os.environ.get('EXAM_TRACKER_DESKTOP_DATA_DIR', '').strip()
    if override:
        base = Path(override)
    else:
        local_app = os.environ.get('LOCALAPPDATA', '').strip()
        base = Path(local_app) / 'PersonalExamTracker' if local_app else Path.home() / '.personal_exam_tracker'
    base.mkdir(parents=True, exist_ok=True)
    return base


def get_desktop_config_path() -> Path:
    override = os.environ.get('EXAM_TRACKER_DESKTOP_CONFIG', '').strip()
    if override:
        p = Path(override)
        p.parent.mkdir(parents=True, exist_ok=True)
        return p
    return get_desktop_data_dir() / 'desktop_config.json'


def _update_config_cache(cfg_path: Path, data: dict) -> None:
    global _CONFIG_CACHE, _CONFIG_CACHE_PATH, _CONFIG_CACHE_MTIME, _CONFIG_CACHE_SIZE
    try:
        st = cfg_path.stat()
        _CONFIG_CACHE_MTIME = st.st_mtime_ns
        _CONFIG_CACHE_SIZE = st.st_size
    except OSError:
        _CONFIG_CACHE_MTIME = -1
        _CONFIG_CACHE_SIZE = -1
    _CONFIG_CACHE_PATH = str(cfg_path)
    _CONFIG_CACHE = copy.deepcopy(data)


def load_desktop_config() -> dict:
    """Loads desktop_config.json safely with in-memory mtime caching and transient-read retries."""
    with _CONFIG_LOCK:
        cfg_path = get_desktop_config_path()
        try:
            st = cfg_path.stat()
            file_existed = True
            if (
                _CONFIG_CACHE is not None
                and str(cfg_path) == _CONFIG_CACHE_PATH
                and st.st_mtime_ns == _CONFIG_CACHE_MTIME
                and st.st_size == _CONFIG_CACHE_SIZE
            ):
                return copy.deepcopy(_CONFIG_CACHE)
        except OSError:
            file_existed = cfg_path.exists()

        data: dict = {}
        read_succeeded = not file_existed

        if file_existed:
            for attempt in range(6):
                try:
                    raw_text = cfg_path.read_text(encoding='utf-8')
                    loaded = json.loads(raw_text)
                    if isinstance(loaded, dict):
                        data = loaded
                        read_succeeded = True
                    break
                except PermissionError:
                    if attempt < 5:
                        time.sleep(0.05)
                except (OSError, json.JSONDecodeError):
                    if attempt < 2:
                        time.sleep(0.04)
                    else:
                        break

        changed = False
        if not data.get('secret_key') or len(str(data.get('secret_key'))) < 32:
            data['secret_key'] = secrets.token_urlsafe(48)
            changed = True
        if 'setup_completed' not in data:
            data['setup_completed'] = False
            changed = True
        if 'lock_timeout_minutes' not in data:
            data['lock_timeout_minutes'] = 10
            changed = True

        # Never clobber an existing file if it was only temporarily locked for reading
        if changed and is_desktop_mode() and read_succeeded:
            try:
                save_desktop_config(data)
            except PermissionError:
                pass
        elif read_succeeded:
            _update_config_cache(cfg_path, data)
        return copy.deepcopy(data)


def _atomic_write_json(target_path: Path, data: dict, prefix: str = 'cfg_') -> None:
    """Thread-safe atomic JSON write with Windows transient-lock retries."""
    target_path.parent.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(data, indent=2)
    last_exc: Exception | None = None

    for attempt in range(10):
        tmp_path: Path | None = None
        try:
            with tempfile.NamedTemporaryFile(
                mode='w',
                encoding='utf-8',
                dir=str(target_path.parent),
                prefix=prefix,
                suffix='.tmp',
                delete=False,
            ) as tf:
                tmp_path = Path(tf.name)
                tf.write(payload)
                tf.flush()
                os.fsync(tf.fileno())
            os.replace(tmp_path, target_path)
            tmp_path = None
            return
        except PermissionError as exc:
            last_exc = exc
            time.sleep(0.06 * (attempt + 1))
        except OSError as exc:
            last_exc = exc
            time.sleep(0.05 * (attempt + 1))
        finally:
            if tmp_path is not None and tmp_path.exists():
                try:
                    tmp_path.unlink(missing_ok=True)
                except OSError:
                    pass

    if last_exc is not None:
        raise last_exc


def save_desktop_config(data: dict) -> None:
    """Thread-safe atomic write to desktop_config.json using a unique temp file and Windows retries."""
    with _CONFIG_LOCK:
        cfg_path = get_desktop_config_path()
        _atomic_write_json(cfg_path, data, prefix='desktop_config_')
        _update_config_cache(cfg_path, data)


DEFAULT_SMTP_CONFIG = {
    'enabled': False,
    'email': '',
    'recipient_email': '',
    'app_password': '',
    'smtp_host': 'smtp.gmail.com',
    'smtp_port': 587,
    'rule_last_date': True,
    'rule_city_intimation': True,
    'rule_admit_card': True,
    'rule_exam_5d': True,
    'rule_exam_1d': True,
    'rule_tentative': True,
    'rule_answer_key_result': True,
    'last_email_status': '',
    'last_email_at': '',
}


def get_smtp_config() -> dict:
    """Returns local private SMTP & email reminder settings without touching source code."""
    with _CONFIG_LOCK:
        cfg = load_desktop_config()
        smtp = dict(DEFAULT_SMTP_CONFIG)
        raw = cfg.get('smtp')
        if isinstance(raw, dict):
            smtp.update(raw)
        return smtp


def save_smtp_config(smtp_updates: dict) -> dict:
    """Updates and persists private SMTP & email reminder settings locally."""
    with _CONFIG_LOCK:
        cfg = load_desktop_config()
        smtp = dict(DEFAULT_SMTP_CONFIG)
        raw = cfg.get('smtp')
        if isinstance(raw, dict):
            smtp.update(raw)
        smtp.update(smtp_updates)
        cfg['smtp'] = smtp
        save_desktop_config(cfg)
        return smtp


def get_list_view_preference(page_key: str) -> dict:
    """Returns saved default filter/sort preset for a list view ('list', 'schedule', 'attendance', 'results')."""
    with _CONFIG_LOCK:
        cfg = load_desktop_config()
        views = cfg.get('list_views')
        if isinstance(views, dict):
            raw = views.get(page_key)
            if isinstance(raw, dict):
                return dict(raw)
        return {}


def save_list_view_preference(page_key: str, prefs: dict | None) -> dict:
    """Persists or clears a saved default filter/sort preset for a list view."""
    with _CONFIG_LOCK:
        cfg = load_desktop_config()
        views = dict(cfg.get('list_views') or {}) if isinstance(cfg.get('list_views'), dict) else {}
        cleaned = {
            str(k): str(v).strip()
            for k, v in (prefs or {}).items()
            if str(v).strip()
        }
        if cleaned:
            views[page_key] = cleaned
        else:
            views.pop(page_key, None)
        cfg['list_views'] = views
        save_desktop_config(cfg)
        return cleaned


WINDOWS_TASK_NAME = 'PersonalExamTrackerDailyRecall'


def _hidden_subprocess_kwargs() -> dict:
    """Returns Windows flags that completely prevent console windows from opening."""
    if os.name != 'nt':
        return {}
    import subprocess
    return {
        'creationflags': getattr(subprocess, 'CREATE_NO_WINDOW', 0x08000000),
    }


def _resolve_background_runner_parts() -> tuple[str, str, str]:
    """Returns (executable, arguments, working_dir) for headless background reminder execution."""
    if getattr(sys, 'frozen', False):
        exe = Path(sys.executable).resolve()
        return (str(exe), '--send-due-reminders', str(exe.parent))
    exe_candidate = get_resource_base_dir() / 'electron' / 'backend' / 'ExamTrackerBackend' / 'ExamTrackerBackend.exe'
    if exe_candidate.exists():
        return (str(exe_candidate.resolve()), '--send-due-reminders', str(exe_candidate.resolve().parent))
    py_dir = Path(sys.executable).resolve().parent
    pythonw = py_dir / 'pythonw.exe'
    py_bin = pythonw if pythonw.exists() else Path(sys.executable).resolve()
    backend_py = get_resource_base_dir() / 'desktop_backend.py'
    return (str(py_bin), f'"{backend_py.resolve()}" --send-due-reminders', str(get_resource_base_dir()))


def get_windows_background_task_status(live_query: bool = False) -> dict:
    """Returns cached status instantaneously on UI views, or queries schtasks when live_query=True."""
    import subprocess
    if os.name != 'nt':
        return {'installed': False, 'status_text': 'Windows Task Scheduler only.', 'time': '09:00', 'task_to_run': ''}
    cfg = get_smtp_config()
    saved_time = str(cfg.get('bg_task_time') or '09:00')
    if not live_query:
        if cfg.get('bg_task_opt_out'):
            return {'installed': False, 'status_text': 'Disabled by user', 'time': saved_time, 'task_to_run': ''}
        if cfg.get('bg_task_installed'):
            return {
                'installed': True,
                'status_text': f'Active (Daily {saved_time} + At Windows Logon + Missed Catch-up)',
                'time': saved_time,
                'task_to_run': str(cfg.get('bg_task_exe') or ''),
            }
        return {'installed': False, 'status_text': 'Pending automatic setup', 'time': saved_time, 'task_to_run': ''}

    try:
        res = subprocess.run(
            ['schtasks', '/Query', '/TN', WINDOWS_TASK_NAME, '/FO', 'LIST'],
            capture_output=True,
            text=True,
            timeout=10,
            **_hidden_subprocess_kwargs(),
        )
        if res.returncode == 0:
            next_run = ''
            task_run = ''
            for line in res.stdout.splitlines():
                if 'Next Run Time:' in line:
                    next_run = line.split(':', 1)[1].strip()
                elif 'Task To Run:' in line:
                    task_run = line.split(':', 1)[1].strip()
            return {
                'installed': True,
                'status_text': f'Active (Daily {saved_time} + At Windows Logon + Missed Catch-up | Next: {next_run or saved_time})',
                'time': saved_time,
                'task_to_run': task_run,
            }
    except Exception:
        pass
    return {'installed': False, 'status_text': 'Not installed yet', 'time': saved_time, 'task_to_run': ''}


def install_windows_background_task(time_hhmm: str = '09:00') -> dict:
    """Registers a silent Windows Scheduled Task via XML (zero PowerShell flash)."""
    import datetime
    import re
    import subprocess
    from xml.sax.saxutils import escape
    if os.name != 'nt':
        return {'ok': False, 'message': 'Windows Task Scheduler is only supported on Windows.'}
    cleaned_time = (time_hhmm or '09:00').strip()
    if not re.match(r'^([01]\d|2[0-3]):[0-5]\d$', cleaned_time):
        cleaned_time = '09:00'

    exe_path, arg_str, work_dir = _resolve_background_runner_parts()
    start_dt = f'{datetime.date.today().isoformat()}T{cleaned_time}:00'
    user_id = escape(os.environ.get('USERDOMAIN', '') + '\\' + os.environ.get('USERNAME', '')) if os.environ.get('USERDOMAIN') and os.environ.get('USERNAME') else ''
    logon_block = (
        f'    <LogonTrigger>\n      <Enabled>true</Enabled>\n'
        + (f'      <UserId>{user_id}</UserId>\n' if user_id else '')
        + '    </LogonTrigger>\n'
    )
    xml_body = (
        '<?xml version="1.0" encoding="UTF-16"?>\n'
        '<Task version="1.2" xmlns="http://schemas.microsoft.com/windows/2004/02/mit/task">\n'
        '  <Triggers>\n'
        '    <CalendarTrigger>\n'
        f'      <StartBoundary>{start_dt}</StartBoundary>\n'
        '      <Enabled>true</Enabled>\n'
        '      <ScheduleByDay><DaysInterval>1</DaysInterval></ScheduleByDay>\n'
        '    </CalendarTrigger>\n'
        f'{logon_block}'
        '  </Triggers>\n'
        '  <Settings>\n'
        '    <MultipleInstancesPolicy>IgnoreNew</MultipleInstancesPolicy>\n'
        '    <DisallowStartIfOnBatteries>false</DisallowStartIfOnBatteries>\n'
        '    <StopIfGoingOnBatteries>false</StopIfGoingOnBatteries>\n'
        '    <StartWhenAvailable>true</StartWhenAvailable>\n'
        '    <Hidden>true</Hidden>\n'
        '    <ExecutionTimeLimit>PT5M</ExecutionTimeLimit>\n'
        '  </Settings>\n'
        '  <Actions Context="Author">\n'
        '    <Exec>\n'
        f'      <Command>{escape(exe_path)}</Command>\n'
        f'      <Arguments>{escape(arg_str)}</Arguments>\n'
        f'      <WorkingDirectory>{escape(work_dir)}</WorkingDirectory>\n'
        '    </Exec>\n'
        '  </Actions>\n'
        '</Task>\n'
    )

    xml_path: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(mode='w', encoding='utf-16', suffix='.xml', delete=False) as tf:
            xml_path = Path(tf.name)
            tf.write(xml_body)
        res = subprocess.run(
            ['schtasks', '/Create', '/TN', WINDOWS_TASK_NAME, '/XML', str(xml_path), '/F'],
            capture_output=True,
            text=True,
            timeout=15,
            **_hidden_subprocess_kwargs(),
        )
        if res.returncode == 0:
            save_smtp_config({
                'bg_task_time': cleaned_time,
                'bg_task_opt_out': False,
                'bg_task_installed': True,
                'bg_task_exe': exe_path,
            })
            return {
                'ok': True,
                'message': f'Background email scheduler enabled (Daily {cleaned_time} + At Windows Logon + Catch-up; works even when app is closed).',
            }
        # Simple daily fallback
        fb = subprocess.run(
            ['schtasks', '/Create', '/TN', WINDOWS_TASK_NAME, '/TR', f'"{exe_path}" {arg_str}', '/SC', 'DAILY', '/ST', cleaned_time, '/F'],
            capture_output=True,
            text=True,
            timeout=15,
            **_hidden_subprocess_kwargs(),
        )
        if fb.returncode == 0:
            save_smtp_config({
                'bg_task_time': cleaned_time,
                'bg_task_opt_out': False,
                'bg_task_installed': True,
                'bg_task_exe': exe_path,
            })
            return {'ok': True, 'message': f'Background email scheduler enabled daily at {cleaned_time}.'}
        err = (res.stderr or fb.stderr or 'Unknown error').strip()
        return {'ok': False, 'message': f'Could not create Windows scheduled task: {err}'}
    except Exception as exc:
        return {'ok': False, 'message': f'Task Scheduler error: {exc}'}
    finally:
        if xml_path is not None and xml_path.exists():
            try:
                xml_path.unlink(missing_ok=True)
            except OSError:
                pass


def remove_windows_background_task() -> dict:
    """Removes the daily Windows Scheduled Task cleanly."""
    import subprocess
    if os.name != 'nt':
        return {'ok': False, 'message': 'Windows Task Scheduler is only supported on Windows.'}
    save_smtp_config({'bg_task_opt_out': True, 'bg_task_installed': False})
    try:
        res = subprocess.run(
            ['schtasks', '/Delete', '/TN', WINDOWS_TASK_NAME, '/F'],
            capture_output=True,
            text=True,
            timeout=15,
            **_hidden_subprocess_kwargs(),
        )
        if res.returncode == 0:
            return {'ok': True, 'message': 'Windows background email task disabled.'}
        return {'ok': True, 'message': 'Background task was already disabled.'}
    except Exception as exc:
        return {'ok': False, 'message': f'Task Scheduler error: {exc}'}


def ensure_background_task_if_opted_in() -> None:
    """Auto-registers or repairs the silent Windows background task only when needed."""
    if os.name != 'nt' or not is_desktop_mode() or 'test' in sys.argv:
        return
    cfg = load_desktop_config()
    if not cfg.get('setup_completed'):
        return
    smtp = get_smtp_config()
    if smtp.get('bg_task_opt_out'):
        return
    exe_path, _, _ = _resolve_background_runner_parts()
    cached_exe = str(smtp.get('bg_task_exe') or '').lower()
    if smtp.get('bg_task_installed') and exe_path and exe_path.lower() == cached_exe:
        return
    status = get_windows_background_task_status(live_query=True)
    registered = (status.get('task_to_run') or '').lower()
    if not status.get('installed') or (exe_path and exe_path.lower() not in registered):
        install_windows_background_task(time_hhmm=str(smtp.get('bg_task_time') or '09:00'))
    else:
        save_smtp_config({'bg_task_installed': True, 'bg_task_exe': exe_path})


def default_suggested_db_path() -> Path:
    docs = Path.home() / 'Documents' / 'PersonalExamTracker'
    return docs / 'exam_tracker.sqlite3'


def normalize_db_path(raw_path: str) -> Path:
    """Normalizes and validates a user-chosen SQLite database file path."""
    cleaned = (raw_path or '').strip().strip('"').strip("'")
    if not cleaned:
        raise ValueError('Please enter or browse a database file path.')
    p = Path(os.path.expandvars(os.path.expanduser(cleaned)))
    if not p.is_absolute():
        raise ValueError('Database path must be an absolute path (for example, D:\\ExamData\\exam_tracker.sqlite3).')
    if p.exists() and p.is_dir():
        p = p / 'exam_tracker.sqlite3'
    elif p.suffix.lower() not in {'.sqlite3', '.sqlite', '.db'}:
        if p.suffix:
            raise ValueError('Database file must end with .sqlite3, .sqlite, or .db.')
        p = p / 'exam_tracker.sqlite3'
    return p


def get_active_db_path(project_base_dir: Path) -> Path:
    """Determines SQLite DB path for settings.py before Django initializes."""
    env_override = os.environ.get('SQLITE_PATH', '').strip()
    if env_override:
        return Path(env_override)
    if is_desktop_mode():
        cfg = load_desktop_config()
        db_str = (cfg.get('db_path') or '').strip()
        if cfg.get('setup_completed') and db_str:
            p = Path(db_str)
            p.parent.mkdir(parents=True, exist_ok=True)
            return p
        return get_desktop_data_dir() / 'bootstrap.sqlite3'
    return project_base_dir / 'db.sqlite3'


def get_active_media_root(project_base_dir: Path, db_path: Path) -> Path:
    """Keeps uploaded PDFs in a 'media' folder next to the chosen SQLite DB in desktop mode."""
    if is_desktop_mode():
        cfg = load_desktop_config()
        if cfg.get('setup_completed') and cfg.get('db_path'):
            media_dir = db_path.parent / 'media'
            media_dir.mkdir(parents=True, exist_ok=True)
            return media_dir
        media_dir = get_desktop_data_dir() / 'bootstrap_media'
        media_dir.mkdir(parents=True, exist_ok=True)
        return media_dir
    return project_base_dir / 'media'


def hash_lock_password(raw_password: str) -> str:
    """Hashes the Always-On Screen Lock password using PBKDF2-HMAC-SHA-256 (310k)."""
    if not raw_password or len(raw_password) < 4:
        raise ValueError('Screen Lock password must be at least 4 characters.')
    salt = os.urandom(16)
    dk = hashlib.pbkdf2_hmac('sha256', raw_password.encode('utf-8'), salt, PBKDF2_ITERATIONS)
    return 'pbkdf2_sha256${}${}${}'.format(
        PBKDF2_ITERATIONS,
        base64.b64encode(salt).decode('ascii'),
        base64.b64encode(dk).decode('ascii'),
    )


def verify_lock_password(raw_password: str, stored_hash: str) -> bool:
    """Verifies a Screen Lock password in constant time."""
    if not raw_password or not stored_hash:
        return False
    try:
        alg, iters_s, salt_b64, hash_b64 = stored_hash.split('$', 3)
        if alg != 'pbkdf2_sha256':
            return False
        iters = int(iters_s)
        salt = base64.b64decode(salt_b64)
        expected = base64.b64decode(hash_b64)
    except (ValueError, TypeError):
        return False
    actual = hashlib.pbkdf2_hmac('sha256', raw_password.encode('utf-8'), salt, iters)
    return hmac.compare_digest(actual, expected)


def sqlite_backup_copy(source_db: Path, target_db: Path) -> None:
    """Safely copies an SQLite database using the online backup API."""
    target_db.parent.mkdir(parents=True, exist_ok=True)
    src = sqlite3.connect(str(source_db))
    try:
        dst = sqlite3.connect(str(target_db))
        try:
            src.backup(dst)
        finally:
            dst.close()
    finally:
        src.close()


def switch_django_database(new_db_path: Path, copy_from: Path | None = None, run_migrate: bool = True) -> Path:
    """Safely switches active Django SQLite DB path + MEDIA_ROOT at runtime."""
    from django.conf import settings
    from django.core.management import call_command
    from django.db import connections

    old_db_path = Path(str(settings.DATABASES['default']['NAME']))
    old_media_root = Path(str(settings.MEDIA_ROOT))

    connections.close_all()
    new_db_path.parent.mkdir(parents=True, exist_ok=True)

    if copy_from and copy_from.exists() and copy_from.resolve() != new_db_path.resolve():
        sqlite_backup_copy(copy_from, new_db_path)

    new_media_root = new_db_path.parent / 'media'
    new_media_root.mkdir(parents=True, exist_ok=True)

    if copy_from and old_media_root.exists() and old_media_root.resolve() != new_media_root.resolve():
        for item in old_media_root.rglob('*'):
            if item.is_file():
                rel = item.relative_to(old_media_root)
                dest = new_media_root / rel
                dest.parent.mkdir(parents=True, exist_ok=True)
                if not dest.exists():
                    shutil.copy2(item, dest)

    settings.DATABASES['default']['NAME'] = str(new_db_path)
    settings.MEDIA_ROOT = new_media_root
    connections.close_all()

    if run_migrate:
        call_command('migrate', verbosity=0)

    os.environ['SQLITE_PATH'] = str(new_db_path)
    _ = old_db_path  # preserved unless user manually deletes old copy
    return new_db_path


DEFAULT_UPDATE_CONFIG = {
    'github_repo': '',
    'auto_check_on_launch': True,
}


def normalize_github_repo(raw_repo: str) -> str:
    """Validates and normalizes 'owner/repo' or GitHub repository URL into 'owner/repo'."""
    import re
    val = (raw_repo or '').strip()
    if not val:
        return ''
    val = re.sub(r'^https?://(www\.)?github\.com/', '', val, flags=re.IGNORECASE)
    val = re.sub(r'^github\.com/', '', val, flags=re.IGNORECASE)
    val = val.strip().strip('/')
    if val.lower().endswith('.git'):
        val = val[:-4]
    parts = [p for p in val.split('/') if p]
    if len(parts) < 2:
        raise ValueError('Enter GitHub repository as owner/repo (for example: yourname/personal-exam-tracker).')
    owner, repo = parts[0], parts[1]
    seg_re = re.compile(r'^[A-Za-z0-9._-]+$')
    if not seg_re.match(owner) or not seg_re.match(repo) or '..' in owner or '..' in repo:
        raise ValueError('GitHub owner and repository name may only contain letters, numbers, ".", "_", or "-".')
    return f'{owner}/{repo}'


def get_electron_package_path() -> Path:
    """Returns path to electron/package.json (dev workspace or bundled resource)."""
    override = os.environ.get('EXAM_TRACKER_ELECTRON_PKG', '').strip()
    if override:
        return Path(override)
    return get_resource_base_dir() / 'electron' / 'package.json'


def _read_bundled_default_github_repo() -> str:
    """Reads optional default updateConfig.githubRepo from electron/package.json when present."""
    pkg_path = get_electron_package_path()
    if not pkg_path.exists():
        return ''
    try:
        pkg = json.loads(pkg_path.read_text(encoding='utf-8'))
        raw = ((pkg.get('updateConfig') or {}) if isinstance(pkg, dict) else {}).get('githubRepo', '')
        return normalize_github_repo(str(raw or ''))
    except (OSError, ValueError, json.JSONDecodeError):
        return ''


def get_update_config() -> dict:
    """Returns GitHub Releases auto-update configuration stored in desktop_config.json."""
    with _CONFIG_LOCK:
        cfg = load_desktop_config()
        upd = dict(DEFAULT_UPDATE_CONFIG)
        raw = cfg.get('update')
        if isinstance(raw, dict):
            upd.update(raw)
        saved_repo = str(upd.get('github_repo') or '').strip()
        bundled_repo = _read_bundled_default_github_repo()
        effective_repo = saved_repo or bundled_repo
        return {
            'github_repo': saved_repo,
            'bundled_repo': bundled_repo,
            'effective_repo': effective_repo,
            'auto_check_on_launch': bool(upd.get('auto_check_on_launch', True)),
        }


def save_update_config(github_repo: str | None = None, auto_check_on_launch: bool | None = None) -> dict:
    """Validates and persists GitHub Releases update settings in desktop_config.json."""
    with _CONFIG_LOCK:
        cfg = load_desktop_config()
        upd = dict(DEFAULT_UPDATE_CONFIG)
        raw = cfg.get('update')
        if isinstance(raw, dict):
            upd.update(raw)
        if github_repo is not None:
            upd['github_repo'] = normalize_github_repo(github_repo)
        if auto_check_on_launch is not None:
            upd['auto_check_on_launch'] = bool(auto_check_on_launch)
        cfg['update'] = upd
        save_desktop_config(cfg)
        return get_update_config()


def is_frozen_build() -> bool:
    """True when running inside a PyInstaller frozen executable."""
    return bool(getattr(sys, 'frozen', False))


def get_owner_portal_config_path() -> Path:
    """Returns path to bundled/source config/owner_portal.json (with test env override)."""
    override = os.environ.get('EXAM_TRACKER_OWNER_CONFIG', '').strip()
    if override:
        return Path(override)
    return get_resource_base_dir() / 'config' / 'owner_portal.json'


def is_owner_portal_writable() -> bool:
    """Owner Portal passkey & bundled build files are writable only in non-frozen dev/source mode."""
    if is_frozen_build() and not os.environ.get('EXAM_TRACKER_OWNER_CONFIG', '').strip():
        return False
    cfg_path = get_owner_portal_config_path()
    target_dir = cfg_path.parent
    return target_dir.exists() or os.access(target_dir.parent, os.W_OK)


def load_owner_portal_config() -> dict:
    """Loads developer Owner Portal security configuration."""
    with _CONFIG_LOCK:
        env_hash = os.environ.get('EXAM_ORBIT_OWNER_PASSKEY_HASH', '').strip()
        cfg_path = get_owner_portal_config_path()
        data: dict = {}
        if cfg_path.exists():
            try:
                loaded = json.loads(cfg_path.read_text(encoding='utf-8'))
                if isinstance(loaded, dict):
                    data = loaded
            except (OSError, json.JSONDecodeError):
                data = {}
        if env_hash:
            data['passkey_hash'] = env_hash
        return data


def has_owner_passkey() -> bool:
    """Returns True when an Owner Portal passkey hash or env key is configured."""
    if os.environ.get('EXAM_ORBIT_OWNER_KEY', '').strip():
        return True
    return bool(load_owner_portal_config().get('passkey_hash'))


def _hash_pbkdf2(raw_secret: str, min_len: int, label: str) -> str:
    if not raw_secret or len(raw_secret) < min_len:
        raise ValueError(f'{label} must be at least {min_len} characters.')
    salt = os.urandom(16)
    dk = hashlib.pbkdf2_hmac('sha256', raw_secret.encode('utf-8'), salt, PBKDF2_ITERATIONS)
    return 'pbkdf2_sha256${}${}${}'.format(
        PBKDF2_ITERATIONS,
        base64.b64encode(salt).decode('ascii'),
        base64.b64encode(dk).decode('ascii'),
    )


def set_owner_passkey(raw_passkey: str) -> None:
    """Hashes and persists the Owner Portal developer passkey to config/owner_portal.json."""
    if not is_owner_portal_writable():
        raise PermissionError('Owner Portal passkey cannot be modified inside a packaged executable.')
    with _CONFIG_LOCK:
        cfg_path = get_owner_portal_config_path()
        data = load_owner_portal_config()
        data['passkey_hash'] = _hash_pbkdf2(raw_passkey, 6, 'Owner Portal passkey')
        data['updated_at'] = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
        _atomic_write_json(cfg_path, data, prefix='owner_portal_')


def verify_owner_passkey(raw_passkey: str) -> bool:
    """Verifies the developer Owner Portal passkey in constant time."""
    env_plain = os.environ.get('EXAM_ORBIT_OWNER_KEY', '').strip()
    if env_plain and raw_passkey and hmac.compare_digest(raw_passkey, env_plain):
        return True
    stored_hash = str(load_owner_portal_config().get('passkey_hash') or '')
    return verify_lock_password(raw_passkey, stored_hash)


def get_electron_package_metadata() -> dict:
    """Reads build/update metadata from electron/package.json."""
    pkg_path = get_electron_package_path()
    writable = (not is_frozen_build() or bool(os.environ.get('EXAM_TRACKER_ELECTRON_PKG', '').strip())) and pkg_path.exists()
    if not pkg_path.exists():
        return {
            'exists': False,
            'writable': False,
            'version': '',
            'product_name': 'ExamOrbit',
            'app_id': '',
            'github_repo': '',
            'path': str(pkg_path),
        }
    try:
        pkg = json.loads(pkg_path.read_text(encoding='utf-8'))
        build = pkg.get('build') if isinstance(pkg.get('build'), dict) else {}
        upd = pkg.get('updateConfig') if isinstance(pkg.get('updateConfig'), dict) else {}
        return {
            'exists': True,
            'writable': writable,
            'version': str(pkg.get('version') or ''),
            'product_name': str(build.get('productName') or pkg.get('name') or 'ExamOrbit'),
            'app_id': str(build.get('appId') or ''),
            'github_repo': str(upd.get('githubRepo') or ''),
            'path': str(pkg_path),
        }
    except (OSError, json.JSONDecodeError):
        return {
            'exists': False,
            'writable': False,
            'version': '',
            'product_name': 'ExamOrbit',
            'app_id': '',
            'github_repo': '',
            'path': str(pkg_path),
        }


def save_bundled_github_repo(github_repo: str) -> str:
    """Applies validated owner/repo to electron/package.json updateConfig.githubRepo in dev mode."""
    pkg_path = get_electron_package_path()
    if is_frozen_build() and not os.environ.get('EXAM_TRACKER_ELECTRON_PKG', '').strip():
        raise PermissionError('Cannot edit electron/package.json inside a packaged executable.')
    if not pkg_path.exists():
        raise FileNotFoundError(f'electron/package.json not found at {pkg_path}')
    normalized = normalize_github_repo(github_repo)
    with _CONFIG_LOCK:
        pkg = json.loads(pkg_path.read_text(encoding='utf-8'))
        if not isinstance(pkg.get('updateConfig'), dict):
            pkg['updateConfig'] = {}
        pkg['updateConfig']['githubRepo'] = normalized
        _atomic_write_json(pkg_path, pkg, prefix='pkg_')
    return normalized


def save_bundled_app_version(raw_version: str) -> str:
    """Validates semver (e.g. 1.0.1) and updates version in electron/package.json in dev mode."""
    import re
    pkg_path = get_electron_package_path()
    if is_frozen_build() and not os.environ.get('EXAM_TRACKER_ELECTRON_PKG', '').strip():
        raise PermissionError('Cannot edit electron/package.json inside a packaged executable.')
    if not pkg_path.exists():
        raise FileNotFoundError(f'electron/package.json not found at {pkg_path}')
    clean = (raw_version or '').strip().lstrip('vV')
    if not re.match(r'^\d+\.\d+\.\d+(?:-[A-Za-z0-9._-]+)?$', clean):
        raise ValueError('Enter a valid semantic version like 1.0.1 or 1.2.0.')
    with _CONFIG_LOCK:
        pkg = json.loads(pkg_path.read_text(encoding='utf-8'))
        pkg['version'] = clean
        _atomic_write_json(pkg_path, pkg, prefix='pkg_')
    return clean
