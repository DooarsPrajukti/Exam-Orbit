"""Headless offline Django + Waitress backend process launched by Electron on 127.0.0.1."""

import argparse
import os
import secrets
import sys
import threading
import time
from pathlib import Path


def _migrate_if_needed() -> None:
    """Runs Django migrations only when pending migrations exist for fast startup."""
    from django.core.management import call_command
    from django.db import connections
    from django.db.migrations.executor import MigrationExecutor

    conn = connections['default']
    executor = MigrationExecutor(conn)
    targets = executor.loader.graph.leaf_nodes()
    if executor.migration_plan(targets):
        call_command('migrate', verbosity=0)
def _start_reminder_scheduler() -> None:
    """Ensures Windows background task is registered and checks due emails while app is open."""
    def worker():
        import desktop_runtime

        try:
            desktop_runtime.ensure_background_task_if_opted_in()
        except Exception:
            pass

        time.sleep(8)
        from django.contrib.auth import get_user_model
        from exams.reminders import send_due_recall_emails

        User = get_user_model()
        while True:
            try:
                cfg = desktop_runtime.get_smtp_config()
                if cfg.get('enabled') and cfg.get('email') and cfg.get('app_password'):
                    owner = User.objects.first()
                    if owner:
                        send_due_recall_emails(owner, smtp_config=cfg, is_test=False)
            except Exception:
                pass
            time.sleep(1800)

    t = threading.Thread(target=worker, daemon=True)
    t.start()


def main() -> int:
    parser = argparse.ArgumentParser(description='ExamOrbit Offline Backend')
    parser.add_argument('--port', type=int, default=0)
    parser.add_argument('--send-due-reminders', action='store_true')
    args, _ = parser.parse_known_args()

    os.environ['EXAM_TRACKER_DESKTOP'] = '1'
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
    if not os.environ.get('EXAM_TRACKER_BOOT_ID'):
        os.environ['EXAM_TRACKER_BOOT_ID'] = secrets.token_hex(16)

    import desktop_runtime

    desktop_runtime.load_desktop_config()

    if args.send_due_reminders:
        try:
            import django
            from django.contrib.auth import get_user_model
            from django.core.management import call_command

            django.setup()
            _migrate_if_needed()
            from exams.reminders import send_due_recall_emails

            User = get_user_model()
            cfg = desktop_runtime.get_smtp_config()
            for owner in User.objects.all():
                if cfg.get('enabled') and cfg.get('email') and cfg.get('app_password'):
                    send_due_recall_emails(owner, smtp_config=cfg, is_test=False)
            return 0
        except Exception as exc:
            # Never show a PyInstaller GUI crash dialog during silent Windows scheduled runs
            try:
                log_file = desktop_runtime.get_desktop_data_dir() / 'reminder_worker.log'
                log_file.write_text(f'{time.strftime("%Y-%m-%d %H:%M:%S")} ERROR: {exc}\n', encoding='utf-8')
            except OSError:
                pass
            return 1

    port = args.port or int(os.environ.get('EXAM_TRACKER_PORT', '0') or '0')
    if port <= 0:
        print('A valid localhost port (--port or EXAM_TRACKER_PORT) is required.', file=sys.stderr)
        return 1
    os.environ['EXAM_TRACKER_PORT'] = str(port)

    import django
    from django.core.wsgi import get_wsgi_application
    from waitress import serve

    django.setup()
    _migrate_if_needed()
    application = get_wsgi_application()
    _start_reminder_scheduler()

    serve(
        app=application,
        host='127.0.0.1',
        port=port,
        threads=8,
        ident='PersonalExamTracker',
    )
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
