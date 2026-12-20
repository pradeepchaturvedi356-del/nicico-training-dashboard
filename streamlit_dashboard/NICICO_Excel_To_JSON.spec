# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['e:\\hasanzadeh\\Claude\\streamlit_dashboard\\cms_bundle_gui.py'],
    pathex=['e:\\hasanzadeh\\Claude\\streamlit_dashboard'],
    binaries=[],
    datas=[],
    hiddenimports=['build_cms_bundle', 'compare_core', 'report_core', 'calendar_core', 'openpyxl.cell._writer'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=['streamlit', 'altair', 'plotly', 'matplotlib', 'scipy'],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='NICICO_Excel_To_JSON',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
