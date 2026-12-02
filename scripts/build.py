"""Build the Windows executable using the version in src/gwent_artwork_composer/version.py."""

from pathlib import Path
import re
import shutil
import sys
import tempfile

import PyInstaller.__main__

SCRIPTS = Path(__file__).resolve().parent
ROOT = SCRIPTS.parent
SRC = ROOT / "src"
DIST = ROOT / "dist"
sys.path.insert(0, str(SRC))

from gwent_artwork_composer.version import __version__  # noqa: E402


def build():
    parts = tuple(int(part) for part in re.match(r"[\d.]*", __version__)[0].strip(".").split(".") if part)
    if not 2 <= len(parts) <= 4 or any(not 0 <= part <= 65535 for part in parts):
        raise ValueError("Version must contain two to four numbers between 0 and 65535.")
    if re.search(r'[<>:"/\\|?*\x00-\x1f]', __version__) or __version__.endswith((" ", ".")):
        raise ValueError("Version contains characters that cannot be used in a Windows filename.")
    executable_name = f"GwentArtworkComposer v{__version__}"
    numbers = parts + (0,) * (4 - len(parts))
    metadata = (SCRIPTS / "version_info.txt").read_text(encoding="utf-8")
    metadata = re.sub(r"(filevers|prodvers)=\([^)]*\)", lambda match: f"{match[1]}={numbers}", metadata)
    for name, value in (("FileVersion", ".".join(map(str, numbers))),
                        ("ProductVersion", __version__),
                        ("OriginalFilename", f"{executable_name}.exe")):
        metadata = re.sub(rf"StringStruct\('{name}', '[^']*'\)",
                          lambda match: f"StringStruct('{name}', {value!r})", metadata)
    with tempfile.TemporaryDirectory(prefix="gwent-build-") as directory:
        temporary = Path(directory)
        resource = temporary / "version_info.txt"
        resource.write_text(metadata, encoding="utf-8")
        PyInstaller.__main__.run([
            "--noconfirm", "--clean", "--onefile", "--windowed",
            "--name", executable_name,
            "--version-file", str(resource),
            "--distpath", str(DIST),
            "--workpath", str(temporary / "build"),
            "--specpath", str(temporary),
            "--paths", str(SRC),
            str(SRC / "gwent_artwork_composer" / "__main__.py"),
        ])
    shutil.copyfile(ROOT / "docs" / "USER_GUIDE.txt", DIST / "README.txt")
    print(f"Build complete: {DIST / (executable_name + '.exe')}")


if __name__ == "__main__":
    build()
