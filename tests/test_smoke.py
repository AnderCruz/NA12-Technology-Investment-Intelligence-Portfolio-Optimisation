"""Check that the local source tree supplies the imported package."""

from pathlib import Path
from unittest import TestCase

import techinvest


class PackageSmokeTest(TestCase):
    def test_import_uses_local_package(self) -> None:
        root = Path(__file__).resolve().parents[1]
        expected = root / "src" / "techinvest" / "__init__.py"
        self.assertEqual(Path(techinvest.__file__).resolve(), expected.resolve())
