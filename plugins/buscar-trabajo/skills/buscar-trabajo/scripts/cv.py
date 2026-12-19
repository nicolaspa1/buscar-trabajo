#!/usr/bin/env python3
"""Genera una CV de una página, formato ATS (una columna, sin tablas ni íconos), desde hechos verificados.

Uso:
  python3 cv.py claves <hechos.json>                         lista las viñetas y proyectos con su clave
  python3 cv.py crear <hechos.json> <spec.json> <carpeta>    crea <carpeta>/<nombre>.pdf, .html y spec.json
        [--reemplazar]   sobrescribe una carpeta existente (solo si esa CV no se ha enviado)
        [--solo-html]    no genera PDF (útil si no hay Chrome/Chromium)

Formato de hechos.json: ver assets/hechos-ejemplo.json de la skill.
spec.json: {"titulo", "resumen", "habilidades": [[grupo, "a, b"]], "vinetas": {id_trabajo: [claves]},
            "proyectos": [claves], "proyectos_primero": bool, "idioma": "es"|"en" (opcional)}

Sale con código 1 si falta una clave, si el PDF no se pudo generar o si tiene más de una página.
Las habilidades que no están en "habilidades_verificadas" se informan como advertencia (código 0).
"""
import html, json, os, pathlib, re, shutil, subprocess, sys, tempfile

TXT = {
    'es': {'resumen': 'Resumen', 'exp': 'Experiencia', 'proy': 'Proyectos', 'hab': 'Habilidades',
           'edu': 'Educación', 'idiomas': 'Idiomas', 'tec': 'Herramientas'},
    'en': {'resumen': 'Summary', 'exp': 'Work Experience', 'proy': 'Projects', 'hab': 'Skills',
           'edu': 'Education', 'idiomas': 'Languages', 'tec': 'Tools'},
}
CSS = '''@page{size:%s;margin:9mm 13mm}body{font-family:Arial,Helvetica,sans-serif;font-size:9.3pt;line-height:1.18;color:#111;margin:0}
a{color:#111}h1{font-size:18pt;margin:0}p{margin:1pt 0}.t{font-size:11.5pt}
h2{font-size:11pt;margin:5pt 0 2pt;border-bottom:1px solid #777;padding-bottom:1pt}
h3{font-size:10.2pt;margin:3.5pt 0 0}ul{margin:1pt 0;padding-left:15pt}li{margin:.6pt 0}'''


def falla(msg):
    sys.stdout.flush()
    print('ERROR:', msg, file=sys.stderr)
    sys.exit(1)


def leer(ruta):
    try:
        with open(ruta, encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        falla(f'no existe {ruta}')
    except json.JSONDecodeError as e:
        falla(f'{ruta} no es JSON válido: {e}')


def esc(t):
    t = html.escape(str(t))
    return re.sub(r'(?<![@\w.-])((?:https?://)?(?:[\w-]+\.)+(?:com|io|dev|co|org|net|ai|app|me)(?:/[\w./%-]*\w)?)(?![\w@-])',
                  lambda m: f'<a href="{m.group(1) if m.group(1).startswith("http") else "https://" + m.group(1)}">{m.group(1)}</a>', t)


def claves(h):
    for t in h.get('experiencia', []):
        print(f"\n[{t['id']}] {t['cargo']}, {t['empresa']} ({t.get('fechas', '')})  por_defecto={t.get('por_defecto', [])}")
        for k, v in t.get('vinetas', {}).items():
            print(f'  {k}: {v}')
    if h.get('proyectos'):
        print('\n[proyectos]')
        for k, (titulo, desc) in h['proyectos'].items():
            print(f'  {k}: {titulo}: {desc}')
    print('\n[habilidades_verificadas]', ', '.join(h.get('habilidades_verificadas', h.get('tecnologias_verificadas', []))))


def no_verificadas(h, spec):
    ver = {x.strip().lower() for x in h.get('habilidades_verificadas', h.get('tecnologias_verificadas', []))}
    if not ver:
        return []
    fuera = []
    for _, lista in spec.get('habilidades', []):
        for item in re.split(r',|;', lista):
            base = re.sub(r'\(.*?\)', '', item).strip()
            if base and base.lower() not in ver:
                fuera.append(item.strip())
    return fuera


def render(h, spec):
    lang = spec.get('idioma') or h.get('idioma', 'es')
    T = TXT.get(lang, TXT['en'])
    parts = [f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><title>{esc(h["nombre"])} - CV</title>'
             f'<style>{CSS % h.get("tamano_pagina", "Letter")}</style></head><body>',
             f'<h1>{esc(h["nombre"])}</h1>',
             f'<p class="t"><b>{esc(spec.get("titulo") or h.get("titulo", ""))}</b></p>',
             f'<p>{esc(h.get("contacto", ""))}</p>',
             f'<h2>{T["resumen"]}</h2><p>{esc(spec["resumen"])}</p>']

    def proyectos():
        ks = spec.get('proyectos', [])
        if not ks:
            return ''
        P = h.get('proyectos', {})
        return f'<h2>{T["proy"]}</h2><ul>' + ''.join(f'<li><b>{esc(P[k][0])}:</b> {esc(P[k][1])}</li>' for k in ks) + '</ul>'

    if spec.get('proyectos_primero'):
        parts.append(proyectos())
    parts.append(f'<h2>{T["exp"]}</h2>')
    for t in h.get('experiencia', []):
        ks = spec.get('vinetas', {}).get(t['id'], t.get('por_defecto', list(t.get('vinetas', {}))))
        lugar = ' | '.join(x for x in (t.get('lugar'), t.get('fechas')) if x)
        parts.append(f'<h3>{esc(t["cargo"])}, {esc(t["empresa"])} <span style="font-weight:normal">| {esc(lugar)}</span></h3>')
        if ks:
            parts.append('<ul>' + ''.join(f'<li>{esc(t["vinetas"][k])}</li>' for k in ks) + '</ul>')
        herr = t.get('herramientas') or t.get('tecnologias')
        if herr:
            parts.append(f'<p><b>{T["tec"]}:</b> {esc(herr)}</p>')
    if not spec.get('proyectos_primero'):
        parts.append(proyectos())
    hab = list(spec.get('habilidades', []))
    if h.get('idiomas') and not any(g.lower() in ('idiomas', 'languages') for g, _ in hab):
        hab.append([T['idiomas'], h['idiomas']])
    if hab:
        parts.append(f'<h2>{T["hab"]}</h2>' + ''.join(f'<p><b>{esc(g)}:</b> {esc(l)}</p>' for g, l in hab))
    if h.get('educacion'):
        parts.append(f'<h2>{T["edu"]}</h2>')
        for e in h['educacion']:
            parts.append(f'<p><b>{esc(e["titulo"])}</b>, {esc(e["institucion"])} | {esc(e.get("fechas", ""))}</p>')
    parts.append('</body></html>')
    return '\n'.join(parts)


def validar_claves(h, spec):
    errores = []
    ids = {t['id']: t for t in h.get('experiencia', [])}
    for tid, ks in spec.get('vinetas', {}).items():
        if tid not in ids:
            errores.append(f'trabajo "{tid}" no existe en hechos.json (hay: {", ".join(ids)})')
            continue
        for k in ks:
            if k not in ids[tid].get('vinetas', {}):
                errores.append(f'clave "{k}" no existe en el trabajo "{tid}"')
    for t in ids.values():
        if t['id'] not in spec.get('vinetas', {}):
            for k in t.get('por_defecto', []):
                if k not in t.get('vinetas', {}):
                    errores.append(f'por_defecto "{k}" no existe en el trabajo "{t["id"]}"')
    for k in spec.get('proyectos', []):
        if k not in h.get('proyectos', {}):
            errores.append(f'proyecto "{k}" no existe en hechos.json')
    if not spec.get('resumen'):
        errores.append('falta "resumen" en el spec')
    if not h.get('nombre') or h.get('nombre') == 'COMPLETAR' or h.get('_completar'):
        errores.append('hechos.json todavía es la plantilla: llénalo con los datos reales de la persona y borra "_completar"')
    if h.get('_ejemplo'):
        errores.append('hechos.json es el EJEMPLO ficticio: no se puede usar para una CV real')
    if not h.get('experiencia'):
        errores.append('hechos.json no tiene experiencia')
    return errores


def navegador():
    cand = [os.environ.get('CHROME'),
            '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
            '/Applications/Chromium.app/Contents/MacOS/Chromium',
            '/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge',
            r'C:\Program Files\Google\Chrome\Application\chrome.exe',
            r'C:\Program Files (x86)\Google\Chrome\Application\chrome.exe',
            r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe']
    cand += [shutil.which(x) for x in ('google-chrome', 'google-chrome-stable', 'chromium', 'chromium-browser', 'msedge')]
    return next((c for c in cand if c and os.path.exists(c)), None)


def paginas(pdf):
    if shutil.which('pdfinfo'):
        out = subprocess.run(['pdfinfo', pdf], capture_output=True, text=True).stdout
        m = re.search(r'Pages:\s+(\d+)', out)
        if m:
            return int(m.group(1))
    data = open(pdf, 'rb').read()
    return len(re.findall(rb'/Type\s*/Page(?!s)', data))


def a_pdf(html_path, pdf_path):
    chrome = navegador()
    if chrome:
        with tempfile.TemporaryDirectory() as perfil:
            for _ in range(3):
                try:
                    subprocess.run([chrome, '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
                                    f'--user-data-dir={perfil}', f'--print-to-pdf={pdf_path}',
                                    pathlib.Path(html_path).resolve().as_uri()], capture_output=True, timeout=90)
                except subprocess.TimeoutExpired:
                    pass  # Chrome a veces no cierra aunque ya escribió el PDF
                if os.path.exists(pdf_path) and os.path.getsize(pdf_path) > 1000:
                    return True
    try:
        import weasyprint  # noqa
        weasyprint.HTML(html_path).write_pdf(pdf_path)
        return True
    except Exception:
        return False


def crear(h, spec, carpeta, reemplazar, solo_html):
    errores = validar_claves(h, spec)
    if errores:
        falla('\n  ' + '\n  '.join(errores))
    if os.path.exists(carpeta) and os.listdir(carpeta) and not reemplazar:
        falla(f'{carpeta} ya existe. Si esa CV ya se envió, usa otra carpeta; si no, agrega --reemplazar')
    os.makedirs(carpeta, exist_ok=True)
    import unicodedata
    plano = unicodedata.normalize('NFKD', h['nombre']).encode('ascii', 'ignore').decode()
    base = h.get('nombre_archivo') or re.sub(r'\W+', '_', plano).strip('_') + '_CV'
    html_path = os.path.join(carpeta, base + '.html')
    with open(html_path, 'w', encoding='utf-8') as f:
        f.write(render(h, spec))
    with open(os.path.join(carpeta, 'spec.json'), 'w', encoding='utf-8') as f:
        json.dump(spec, f, ensure_ascii=False, indent=1)
    for x in no_verificadas(h, spec):
        print(f'ADVERTENCIA: "{x}" no está en habilidades_verificadas. Quítala o confírmala con la persona.')
    if solo_html:
        print('ok (solo HTML):', html_path)
        return
    pdf_path = os.path.join(carpeta, base + '.pdf')
    if not a_pdf(html_path, pdf_path):
        falla('no se pudo generar el PDF: instala Chrome/Chromium (o define CHROME=<ruta>) o `pip install weasyprint`. '
              f'El HTML quedó en {html_path} y se puede imprimir a PDF desde el navegador.')
    n = paginas(pdf_path)
    print(f'ok: {pdf_path} | páginas: {n}')
    if n != 1:
        falla(f'la CV tiene {n} páginas; quita viñetas o acorta el resumen hasta que quepa en 1')


def main(a):
    if not a or a[0] in ('-h', '--help'):
        print(__doc__)
        return
    if a[0] == 'claves' and len(a) >= 2:
        claves(leer(a[1]))
    elif a[0] == 'crear' and len(a) >= 4:
        crear(leer(a[1]), leer(a[2]), a[3], '--reemplazar' in a, '--solo-html' in a)
    else:
        print(__doc__)
        sys.exit(2)


if __name__ == '__main__':
    for _s in (sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding='utf-8')
        except Exception:
            pass
    main(sys.argv[1:])
