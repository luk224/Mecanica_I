"""Reconstruye todo lo generado: páginas desde `contenido/`, índice del buscador y página de cambios.

  python herramientas/construir.py          # construye
  python herramientas/construir.py --probar # construye y ejecuta las pruebas rápidas
"""
import pathlib
import subprocess
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
H = RAIZ / 'herramientas'


def correr(*args):
    r = subprocess.run([sys.executable, *map(str, args)], cwd=RAIZ)
    if r.returncode:
        sys.exit(r.returncode)


def main():
    for d in sorted((RAIZ / 'contenido').glob('tema_*')):
        correr(H / 'tema_datos.py', 'generar', int(d.name.split('_')[1]))
    correr(H / 'formulario.py')
    # prioridades.py y practica.py (ruta de estudio y práctica al azar) aún no existen en Mecánica: ver PLAN.md fase E.
    correr(H / 'construir_busqueda.py')
    correr(H / 'exportar_anki.py')
    if (RAIZ / '.git').exists():
        correr(H / 'generar_cambios.py')   # necesita el historial de git
    correr(H / 'icono.py')
    if '--probar' in sys.argv:
        correr(RAIZ / 'pruebas' / 'ejecutar.py', '--rapido')


if __name__ == '__main__':
    main()
