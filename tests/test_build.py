from contextlib import redirect_stdout
import importlib.util
import io
from pathlib import Path
import unittest
from unittest.mock import patch

_SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "build.py"
_spec = importlib.util.spec_from_file_location("build_script", _SCRIPT)
build = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(build)


class BuildTests(unittest.TestCase):
    def test_version_is_used_for_filename_and_metadata(self):
        for version in ("0.2 beta", "1.3.4-rc1"):
            with self.subTest(version=version):
                def check_arguments(arguments):
                    name = f"GwentArtworkComposer v{version}"
                    self.assertEqual(arguments[arguments.index("--name") + 1], name)
                    resource = Path(arguments[arguments.index("--version-file") + 1])
                    metadata = resource.read_text(encoding="utf-8")
                    self.assertIn(f"StringStruct('OriginalFilename', '{name}.exe')", metadata)
                    self.assertIn(f"StringStruct('ProductVersion', '{version}')", metadata)

                with patch.object(build, "__version__", version), \
                     patch.object(build.PyInstaller.__main__, "run", side_effect=check_arguments), \
                     patch.object(build.shutil, "copyfile") as copyfile, \
                     redirect_stdout(io.StringIO()):
                    build.build()
                copyfile.assert_called_once_with(build.ROOT / "docs" / "USER_GUIDE.txt", build.DIST / "README.txt")

    def test_invalid_filename_version_fails_before_building(self):
        with patch.object(build, "__version__", "1.0/invalid"), \
             patch.object(build.PyInstaller.__main__, "run") as run:
            with self.assertRaises(ValueError):
                build.build()
            run.assert_not_called()


if __name__ == "__main__":
    unittest.main()
