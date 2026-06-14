from PyInstaller.utils.hooks import collect_data_files, collect_submodules

archivos_minecraft = collect_data_files('minecraft_launcher_lib')
modulos_minecraft = collect_submodules('minecraft_launcher_lib')

# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['main.py', 'launcher.py'],
    pathex=[],
    binaries=[],
    datas=archivos_minecraft,
    hiddenimports=['minecraft_launcher_lib'] + modulos_minecraft,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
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
    name='main',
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
    icon=['icon.ico'],
)
