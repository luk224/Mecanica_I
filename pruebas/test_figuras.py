"""Figuras SVG sueltas: todo `url(#id)` (p. ej. las puntas de flecha) debe tener su `id` dentro del mismo SVG."""
import re
import sys
import unittest
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from comun import RAIZ, leer  # noqa: E402


class Figuras(unittest.TestCase):
    def test_referencias_url_resueltas(self):
        for f in sorted((RAIZ / 'assets' / 'figs').glob('t*/*.svg')):
            s = leer(f)
            ids = set(re.findall(r'\bid="([^"]+)"', s))
            for ref in set(re.findall(r'url\(#([^)]+)\)', s)):
                with self.subTest(figura=f'{f.parent.name}/{f.name}', ref=ref):
                    self.assertIn(ref, ids, f'{f.name}: url(#{ref}) no existe (flecha sin punta)')


if __name__ == '__main__':
    unittest.main()
