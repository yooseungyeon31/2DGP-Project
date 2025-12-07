# -*- mode: python ; coding: utf-8 -*-
import sys
import os
import pico2d

pico2d_path = os.path.dirname(pico2d.__file__)
block_cipher = None

a = Analysis(
    ['main.py'],
    pathex=[],

    binaries=[('*.dll', '.')],
    datas=[],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)
pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

# [핵심] COLLECT 부분이 사라지고 EXE가 모든 것을 담습니다.
exe = EXE(
    pyz,
    a.scripts,
    a.binaries,  # 바이너리 포함
    a.zipfiles,  # 압축파일 포함
    a.datas,     # 데이터 포함
    [],
    name='mygame',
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