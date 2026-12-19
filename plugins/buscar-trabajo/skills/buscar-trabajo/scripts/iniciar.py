#!/usr/bin/env python3
"""Crea la carpeta de trabajo de una búsqueda de empleo.

Uso: python3 iniciar.py <carpeta>
No sobrescribe archivos que ya existan, así que es seguro correrlo otra vez.
"""
import os, shutil, sys

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    if len(sys.argv) != 2 or sys.argv[1] in ('-h', '--help'):
        print(__doc__)
        sys.exit(0 if len(sys.argv) == 2 else 2)
    raiz = os.path.abspath(sys.argv[1])
    for d in ('perfil', 'cv', 'aplicaciones/fichas', 'aplicaciones/avisos', 'aplicaciones/reservas'):
        os.makedirs(os.path.join(raiz, d), exist_ok=True)
    copias = {'perfil/ficha.md': 'assets/ficha-plantilla.md', 'perfil/hechos.json': 'assets/hechos-plantilla.json'}
    textos = {
        'seguimiento.md': None,
        'proximos-pasos.md': '# Próximos pasos\n\nÚltima revisión del correo: (ninguna)\n\n## Urgente\n\n## Pendiente de la persona\n\n## Notas por fecha\n',
        'aplicaciones/candidatas.md': '# Vacantes revisadas\n\n| Empresa | Cargo | Enlace | Idioma | Fecha del aviso | Sueldo publicado | Decisión y motivo |\n|---|---|---|---|---|---|---|\n',
    }
    creados = []
    for dst, src in copias.items():
        p = os.path.join(raiz, dst)
        if not os.path.exists(p):
            shutil.copy(os.path.join(SKILL, src), p)
            creados.append(dst)
    for dst, txt in textos.items():
        p = os.path.join(raiz, dst)
        if not os.path.exists(p):
            if txt is None:
                sys.path.insert(0, os.path.join(SKILL, 'scripts'))
                from seguimiento import ENCABEZADO
                txt = ENCABEZADO
            open(p, 'w', encoding='utf-8').write(txt)
            creados.append(dst)
    print('Carpeta lista:', raiz)
    print('Creados:', ', '.join(creados) if creados else 'nada nuevo (ya existían)')
    print('Siguiente paso: llenar perfil/ficha.md y perfil/hechos.json con la persona (ver references/perfil.md).')


if __name__ == '__main__':
    for _s in (sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding='utf-8')
        except Exception:
            pass
    main()
