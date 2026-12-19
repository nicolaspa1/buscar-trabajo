#!/usr/bin/env python3
"""Lleva la tabla de solicitudes en seguimiento.md (Markdown, legible para la persona).

Uso (desde la carpeta de trabajo, o con --archivo <ruta>):
  seguimiento.py agregar --empresa E --cargo C [--idioma I] [--sueldo S] [--cv CARPETA] [--enlace URL] [--fecha "18 dic 2026"]
  seguimiento.py estado <n> <Estado> [--nota "texto"] [--fecha ...]
        Estados: Enviada, Llamada, Entrevista, Prueba, Oferta, Rechazo, Retirada
  seguimiento.py existe <empresa> [<cargo>]   dice si ya se postuló y cuántos cargos hay en esa empresa
  seguimiento.py buscar <texto>                filas que contienen el texto
  seguimiento.py resumen                       cuántas hay por estado
  seguimiento.py max-por-empresa N             (con agregar) límite de cargos por empresa; por defecto 3

La fecha es la de hoy, salvo que se pase --fecha. No agrega duplicados (misma empresa y cargo).
"""
import argparse, datetime, os, re, sys, unicodedata

ESTADOS = ['Enviada', 'Llamada', 'Entrevista', 'Prueba', 'Oferta', 'Rechazo', 'Retirada']
COLS = ['#', 'Fecha', 'Empresa', 'Cargo', 'Idioma', 'Estado', 'Sueldo pedido', 'CV', 'Enlace']
MESES = 'ene feb mar abr may jun jul ago sep oct nov dic'.split()
ENCABEZADO = ('# Seguimiento de solicitudes\n\n'
              'Si te llaman: busca la empresa, abre su ficha en aplicaciones/fichas/ y la CV que se envió.\n\n'
              '| ' + ' | '.join(COLS) + ' |\n|' + '---|' * len(COLS) + '\n')


def hoy():
    d = datetime.date.today()
    return f'{d.day} {MESES[d.month - 1]} {d.year}'


def norm(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', ' ', s).strip()


def celda(s):
    return str(s or '').replace('|', '/').replace('\n', ' ').strip()


def leer(ruta):
    if not os.path.exists(ruta):
        return ENCABEZADO, []
    txt = open(ruta, encoding='utf-8').read()
    lineas = txt.split('\n')
    filas, cabeza, fin = [], [], []
    for i, l in enumerate(lineas):
        c = [x.strip() for x in l.strip().strip('|').split('|')]
        if l.startswith('|') and c and c[0].isdigit() and len(c) >= len(COLS):
            filas.append(c[:len(COLS)])
        elif not filas:
            cabeza.append(l)
        else:
            fin.append(l)
    cab = '\n'.join(cabeza)
    if '| # |' not in cab:
        cab = ENCABEZADO.rstrip('\n')
    return cab.rstrip('\n') + '\n', filas, '\n'.join(fin).strip('\n')


def escribir(ruta, cab, filas, fin=''):
    cuerpo = '\n'.join('| ' + ' | '.join(f) + ' |' for f in filas)
    with open(ruta, 'w', encoding='utf-8') as f:
        f.write(cab + cuerpo + '\n' + (('\n' + fin + '\n') if fin else ''))


def cargar(ruta):
    r = leer(ruta)
    return (r[0], r[1], '') if len(r) == 2 else r


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('accion', choices=['agregar', 'estado', 'existe', 'buscar', 'resumen'])
    p.add_argument('args', nargs='*')
    p.add_argument('--archivo', default='seguimiento.md')
    for k in ('empresa', 'cargo', 'idioma', 'sueldo', 'cv', 'enlace', 'fecha', 'nota'):
        p.add_argument('--' + k, default='')
    p.add_argument('--max-por-empresa', type=int, default=3)
    a = p.parse_args()
    cab, filas, fin = cargar(a.archivo)
    fecha = a.fecha or hoy()

    if a.accion == 'agregar':
        if not a.empresa or not a.cargo:
            sys.exit('ERROR: agregar necesita --empresa y --cargo')
        mismas = [f for f in filas if norm(f[2]) == norm(a.empresa)]
        if any(norm(f[3]) == norm(a.cargo) for f in mismas):
            print(f'ya existe: {a.empresa} / {a.cargo}. No se agregó.')
            return
        if len(mismas) >= a.max_por_empresa:
            sys.exit(f'ERROR: ya hay {len(mismas)} cargos en {a.empresa} (máximo {a.max_por_empresa}). Usa --max-por-empresa si la persona lo aprueba.')
        n = max([int(f[0]) for f in filas] or [0]) + 1
        filas.append([str(n), fecha, celda(a.empresa), celda(a.cargo), celda(a.idioma), f'Enviada ({fecha})',
                      celda(a.sueldo), celda(a.cv), celda(a.enlace)])
        escribir(a.archivo, cab, filas, fin)
        print(f'agregada #{n}: {a.empresa} / {a.cargo} | total: {len(filas)}')

    elif a.accion == 'estado':
        if len(a.args) < 2:
            sys.exit('ERROR: uso: estado <n> <Estado> [--nota ...]')
        n, est = a.args[0], ' '.join(a.args[1:])
        match = [e for e in ESTADOS if norm(e) == norm(est)]
        if not match:
            sys.exit(f'ERROR: estado "{est}" no válido. Usa: {", ".join(ESTADOS)}')
        for f in filas:
            if f[0] == n:
                previo = f[5].split(':')[0].strip()
                if previo.split(' (')[0] == match[0] and a.nota and not a.fecha:
                    f[5] = celda(f'{previo}: {a.nota}')  # mismo estado: solo agrega la nota y conserva la fecha
                else:
                    f[5] = celda(f'{match[0]} ({fecha})' + (f': {a.nota}' if a.nota else ''))
                escribir(a.archivo, cab, filas, fin)
                print(f'#{n} {f[2]} / {f[3]} -> {f[5]}')
                return
        sys.exit(f'ERROR: no hay fila #{n}')

    elif a.accion == 'existe':
        if not a.args:
            sys.exit('ERROR: uso: existe <empresa> [<cargo>]')
        emp = a.args[0]
        mismas = [f for f in filas if norm(emp) in norm(f[2]) or norm(f[2]) in norm(emp)]
        if len(a.args) > 1 and any(norm(f[3]) == norm(a.args[1]) for f in mismas):
            print(f'SÍ: ya se postuló a {emp} / {a.args[1]}')
        else:
            print(f'NO para ese cargo. Cargos en {emp}: {len(mismas)}')
        for f in mismas:
            print('  #' + f[0], f[3], '|', f[5])

    elif a.accion == 'buscar':
        t = norm(' '.join(a.args))
        for f in filas:
            if t in norm(' '.join(f)):
                print('| ' + ' | '.join(f) + ' |')

    elif a.accion == 'resumen':
        cuenta = {}
        for f in filas:
            e = f[5].split(' (')[0].split(':')[0].strip()
            cuenta[e] = cuenta.get(e, 0) + 1
        print(f'Total: {len(filas)}')
        for e in ESTADOS + sorted(set(cuenta) - set(ESTADOS)):
            if cuenta.get(e):
                print(f'  {e}: {cuenta[e]}')
        activas = [f for f in filas if f[5].split(' ')[0] in ('Llamada', 'Entrevista', 'Prueba', 'Oferta')]
        if activas:
            print('En proceso:')
            for f in activas:
                print(f'  #{f[0]} {f[2]} / {f[3]} | {f[5]}')


if __name__ == '__main__':
    for _s in (sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding='utf-8')
        except Exception:
            pass
    main()
