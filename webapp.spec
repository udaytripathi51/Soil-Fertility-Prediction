# -*- mode: python ; coding: utf-8 -*-

# Import required modules
block_cipher = None

a = Analysis(
    ['webapp.py'],  # Path to your main script
    pathex=['.'],   # Paths for additional imports
    binaries=[],    # Add binary dependencies if any
    datas=[
        ('<absolute_path_to_streamlit_metadata>', 'streamlit'),  # Correct path
    ],
    hiddenimports=['streamlit'],  # Ensure streamlit is included
    hookspath=[],     # Add custom hooks if needed
    runtime_hooks=[], # Runtime hooks
    excludes=[],      # Exclude specific modules if necessary
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='webapp',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,
)
coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='webapp',
)
