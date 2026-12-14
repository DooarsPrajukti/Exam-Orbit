# -*- mode: python ; coding: utf-8 -*-

from pathlib import Path
from PyInstaller.utils.hooks import collect_all, collect_submodules

project_root = Path(SPECPATH).resolve()

candidate_data_dirs = [
    ('templates', 'templates'),
    ('static', 'static'),
    ('static', 'staticfiles'),
    ('accounts/migrations', 'accounts/migrations'),
    ('dashboard/migrations', 'dashboard/migrations'),
    ('exams/migrations', 'exams/migrations'),
    ('vault/migrations', 'vault/migrations'),
    ('exams/management', 'exams/management'),
    ('accounts/management', 'accounts/management'),
    ('exams/templatetags', 'exams/templatetags'),
]
datas = [
    (str(project_root / src), dst)
    for src, dst in candidate_data_dirs
    if (project_root / src).exists()
]
binaries = []
hiddenimports = [
    'desktop_runtime',
    'config',
    'config.settings',
    'config.urls',
    'config.wsgi',
    'accounts',
    'accounts.desktop',
    'accounts.forms',
    'accounts.models',
    'accounts.urls',
    'accounts.views',
    'dashboard',
    'dashboard.urls',
    'dashboard.views',
    'exams',
    'exams.context_processors',
    'exams.forms',
    'exams.models',
    'exams.reminders',
    'exams.services',
    'exams.signals',
    'exams.urls',
    'exams.views',
    'exams.templatetags',
    'exams.templatetags.exam_extras',
    'vault',
    'vault.models',
    'vault.services',
    'vault.urls',
    'vault.views',
    'waitress',
    'whitenoise',
    'whitenoise.middleware',
    'whitenoise.storage',
    'openpyxl',
    'pypdf',
    'tzdata',
]

hiddenimports += collect_submodules('django.contrib', filter=lambda name: '.gis' not in name)
hiddenimports += collect_submodules('django.core.management')

pkg_datas, pkg_bins, pkg_hidden = collect_all('tzdata')
datas += pkg_datas
binaries += pkg_bins
hiddenimports += pkg_hidden

a = Analysis(
    ['desktop_backend.py'],
    pathex=[str(project_root)],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[
        'PySide6',
        'shiboken6',
        'webview',
        'pythonnet',
        'clr_loader',
        'bottle',
        'pytest',
        'celery',
        'redis',
        'tkinter',
        'pygame',
    ],
    noarchive=False,
)
# Never package any database or spreadsheet file inside the frozen bundle
a.datas = [
    entry for entry in a.datas
    if not str(entry[0]).lower().endswith(('.sqlite3', '.sqlite', '.db', '.xlsx'))
]
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='ExamTrackerBackend',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
    disable_windowed_traceback=False,
    icon=str(project_root / 'static' / 'icons' / 'app_icon.ico'),
)

coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='ExamTrackerBackend',
)
