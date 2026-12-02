# Gwent Artwork Composer

A Windows tool for combining Gwent card artwork from The Witcher 3 and installed
mods. It can also use images supplied by the user. For usage instructions, see
the [user guide](docs/USER_GUIDE.txt).

Ready-to-run executables are published as release downloads, not stored in the
repository.

## License

Copyright (c) 2026 Sameegor.

The source code and documentation in this repository are licensed under
[Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0)](https://creativecommons.org/licenses/by-nc/4.0/).
See [LICENSE](LICENSE) for the full legal text.

You may modify and share this project for non-commercial purposes. When sharing
it or a modified version, credit Sameegor, link to
<https://github.com/navinangka/GwentArtworkComposer> and the license, and state
any changes you made. Commercial use is not permitted.

Because it restricts commercial use, this license is source-available rather
than OSI-approved open source. Card artwork and game files are not included and
belong to CD PROJEKT RED or the respective mod authors; they are not covered by
this license.

## Project layout

```text
GwentArtworkComposer/
├── src/gwent_artwork_composer/   Application package
│   ├── __main__.py               Entry point (python -m gwent_artwork_composer)
│   ├── app.py                    Tkinter user interface
│   ├── composer.py               Artwork selection, projects and mod export
│   ├── mod.py                    Game/mod discovery and load order
│   ├── cache.py                  texture.cache reader/writer
│   ├── bundle.py                 .bundle and metadata.store writer
│   ├── names.py                  Card XML and string parsing
│   ├── dragdrop.py               Windows drag-and-drop support
│   └── version.py                Application version
├── tests/                        Unit and interface tests
├── scripts/
│   ├── build.py                  PyInstaller build script
│   └── version_info.txt          EXE version metadata template
├── docs/
│   ├── USER_GUIDE.txt            End-user guide (shipped as dist\README.txt)
│   └── NexusModPage.txt          Nexus Mods page text (BBCode)
├── build.bat                     One-click build for Windows
├── LICENSE                       CC BY-NC 4.0 license text
└── requirements.txt              Python dependencies
```

## Building from source

### Requirements

- Windows 10 or 11.
- [Python 3.12 or newer](https://www.python.org/downloads/windows/), with pip,
  Tkinter, and the Python launcher (`py`). The standard Windows Python installer
  can provide all three.
- Internet access to install the Python packages in
  [requirements.txt](requirements.txt) (Pillow and PyInstaller).

The Witcher 3 is not needed to build the executable. It is needed to test
scanning actual game files and mods.

### Quick build

Run `build.bat` from the repository folder. On the first run it creates `.venv`
and installs the dependencies.

### Manual build

Open PowerShell in the repository folder.

1. Check that the selected Python version is 3.12 or newer:

   ```powershell
   py -3 --version
   ```

2. Create an isolated Python environment and install the dependencies:

   ```powershell
   py -3 -m venv .venv
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   ```

3. Build the Windows executable:

   ```powershell
   .\.venv\Scripts\python.exe scripts\build.py
   ```

The result is `dist\GwentArtworkComposer v<version>.exe`, using the version in
[version.py](src/gwent_artwork_composer/version.py) (currently
`dist\GwentArtworkComposer v0.2 beta.exe`), plus the user guide as
`dist\README.txt`. A build replaces an existing executable for the same
version; other versions are left untouched. The executable runs without a
separate Python installation.

To run the application directly from source instead:

```powershell
$env:PYTHONPATH = "src"
.\.venv\Scripts\python.exe -m gwent_artwork_composer
```

### Tests

From the repository folder, using the same environment:

```powershell
.\.venv\Scripts\python.exe -m unittest
```

The test suite includes Tkinter interface tests and needs a graphical desktop
session.

### Build details

[scripts/build.py](scripts/build.py) invokes PyInstaller with `--onefile`,
`--windowed`, and `--clean`. It uses
[version.py](src/gwent_artwork_composer/version.py) and
[scripts/version_info.txt](scripts/version_info.txt) for the executable's
version metadata. `--clean` also clears PyInstaller's build cache.

One successful build used 64-bit Python 3.14.4, Pillow 13.0.0, and PyInstaller
6.22.3 on Windows. The commands above install unpinned package versions; changes
in Python, dependencies, or the build environment can change the executable's
size and hash. Builds are not guaranteed to be byte-for-byte identical.
