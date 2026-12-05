"""Utilidades comunes de las pruebas."""
import contextlib
import functools
import http.server
import os
import pathlib
import re
import shutil
import subprocess
import threading

RAIZ = pathlib.Path(__file__).resolve().parent.parent
TEMAS = RAIZ / 'temas'
CONTENIDO = RAIZ / 'contenido'

# Páginas impresas de inicio de cada CAPÍTULO de U (Artés, Mecánica 2.ª ed.; CLAUDE.md §2). El capítulo 9 acaba en la 394
# (el 10, fuera del temario, empieza en la 395). Verificado en fuentes_txt/artes.txt (impresa = PDF + 4).
INICIO_U = {1: 19, 2: 69, 3: 93, 4: 145, 5: 201, 6: 239, 7: 281, 8: 325, 9: 361}
FIN_U = {n: (INICIO_U[n + 1] - 1 if n < 9 else 394) for n in INICIO_U}
# Tema de la guía docente (1-12) -> capítulo del libro U (1-9). Varios temas comparten capítulo.
TEMA_CAP = {1: 1, 2: 1, 3: 2, 4: 3, 5: 3, 6: 4, 7: 4, 8: 5, 9: 6, 10: 7, 11: 8, 12: 9}


def paginas_tema():
    """Páginas de temas numerados: [(num, ruta)]."""
    out = []
    for p in sorted(TEMAS.glob('tema_*.html')):
        m = re.match(r'tema_(\d+)_', p.name)
        if m:
            out.append((int(m.group(1)), p))
    return out


def leer(p):
    return pathlib.Path(p).read_text(encoding='utf8').replace('\r\n', '\n')


def chrome():
    if os.environ.get('CHROME'):
        return os.environ['CHROME']
    for g in ('~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome', '~/.cache/ms-playwright/chromium-*/chrome-win*/chrome.exe'):
        c = sorted(pathlib.Path('~').expanduser().glob(g.replace('~/', '')))
        if c:
            return str(c[-1])
    for n in ('google-chrome', 'chromium', 'chromium-browser', 'chrome'):
        w = shutil.which(n)
        if w:
            return w
    return None


@contextlib.contextmanager
def servidor():
    h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(RAIZ))
    h.log_message = lambda *a, **k: None
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), h)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        yield f'http://127.0.0.1:{srv.server_address[1]}/'
    finally:
        srv.shutdown()


def volcar_dom(url, alto=100000, ms=9000):
    """DOM final de la página tras ejecutar su JavaScript (Chrome sin interfaz)."""
    c = chrome()
    r = subprocess.run([c, '--headless=new', '--no-sandbox', '--disable-gpu', f'--virtual-time-budget={ms}', f'--window-size=1100,{alto}',
                        '--dump-dom', url], capture_output=True, text=True, encoding='utf8', timeout=180)
    return r.stdout
