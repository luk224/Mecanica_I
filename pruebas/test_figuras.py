"""Figuras SVG sueltas: todo `url(#id)` (p. ej. las puntas de flecha) debe tener su `id` dentro del mismo SVG."""
import re
import sys
import unittest
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from comun import RAIZ, leer, paginas_tema  # noqa: E402


class Figuras(unittest.TestCase):
    def test_referencias_url_resueltas(self):
        for f in sorted((RAIZ / 'assets' / 'figs').glob('t*/*.svg')):
            s = leer(f)
            ids = set(re.findall(r'\bid="([^"]+)"', s))
            for ref in set(re.findall(r'url\(#([^)]+)\)', s)):
                with self.subTest(figura=f'{f.parent.name}/{f.name}', ref=ref):
                    self.assertIn(ref, ids, f'{f.name}: url(#{ref}) no existe (flecha sin punta)')

    def test_sin_ids_duplicados_en_pagina(self):
        """Una página no puede repetir un `id` (ni siquiera los de los SVG que se incrustan al cargar): se comprueba la página
        y los SVG referidos con data-svg (una misma figura dos veces en la página duplicaría sus marcadores de flecha)."""
        for _n, pag in paginas_tema():
            html = leer(pag)
            html = re.sub(r'<script.*?</script>', '', html, flags=re.S)
            svgs = re.findall(r'data-svg="\.\./([^"]+)"', html)
            with self.subTest(pagina=pag.name, aspecto='figura repetida'):
                rep = sorted({s for s in svgs if svgs.count(s) > 1})
                self.assertEqual(rep, [], f'{pag.name}: figuras incrustadas más de una vez: {rep}')
            ids = re.findall(r'\bid="([^"]+)"', html)
            for s in set(svgs):
                f = RAIZ / s
                if f.exists():
                    ids += re.findall(r'\bid="([^"]+)"', leer(f))
            rep = sorted({i for i in ids if ids.count(i) > 1})
            with self.subTest(pagina=pag.name, aspecto='ids'):
                self.assertEqual(rep, [], f'{pag.name}: ids duplicados: {rep[:8]}')


if __name__ == '__main__':
    unittest.main()
