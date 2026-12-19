#!/usr/bin/env python3
"""Lista vacantes abiertas de una empresa usando las APIs públicas de Greenhouse, Lever o Ashby.

Uso:
  python3 ats.py <greenhouse|lever|ashby> <empresa> [--filtro texto] [--lugar texto] [--detalle ID] [--json]

<empresa> es el identificador de la URL: boards.greenhouse.io/<empresa>, jobs.lever.co/<empresa>,
jobs.ashbyhq.com/<empresa>. --filtro busca en el título y --lugar en la ubicación (sin distinguir mayúsculas).
--detalle ID muestra el texto completo de una vacante (para guardarlo en aplicaciones/avisos/).
No envía datos personales: solo lee información pública.
"""
import argparse, html, json, re, sys, urllib.error, urllib.request

URLS = {
    'greenhouse': 'https://boards-api.greenhouse.io/v1/boards/{e}/jobs?content=true',
    'lever': 'https://api.lever.co/v0/postings/{e}?mode=json',
    'ashby': 'https://api.ashbyhq.com/posting-api/job-board/{e}?includeCompensation=true',
}


def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'job-search-skill/1.0', 'Accept': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f'ERROR: {e.code} en {url}. Revisa el identificador de la empresa o prueba otro ATS.')
    except urllib.error.URLError as e:
        sys.exit(f'ERROR de red: {e.reason}')


def texto(h):
    h = html.unescape(h or '')
    h = re.sub(r'<(br|/p|/li|/h\d)[^>]*>', '\n', h)
    h = re.sub(r'<li[^>]*>', '- ', h)
    return re.sub(r'\n\s*\n+', '\n\n', re.sub(r'<[^>]+>', '', h)).strip()


def normalizar(ats, data):
    out = []
    if ats == 'greenhouse':
        for j in data.get('jobs', []):
            out.append(dict(id=str(j['id']), titulo=j['title'], lugar=(j.get('location') or {}).get('name', ''),
                            actualizado=(j.get('updated_at') or '')[:10], url=j.get('absolute_url', ''),
                            sueldo='', texto=texto(j.get('content'))))
    elif ats == 'lever':
        for j in data:
            c = j.get('categories', {})
            s = j.get('salaryRange') or {}
            out.append(dict(id=j['id'], titulo=j['text'], lugar=c.get('location', '') + (f" ({j.get('workplaceType')})" if j.get('workplaceType') else ''),
                            actualizado='', url=j.get('hostedUrl', ''),
                            sueldo=f"{s.get('min', '')}-{s.get('max', '')} {s.get('currency', '')} {s.get('interval', '')}".strip(' -') if s else '',
                            texto=(j.get('descriptionPlain') or '') + '\n\n' + '\n\n'.join(
                                l.get('text', '') + '\n' + texto(l.get('content')) for l in j.get('lists', []))))
    else:
        for j in data.get('jobs', []):
            comp = (j.get('compensation') or {}).get('compensationTierSummary') or ''
            lugar = j.get('location', '') + (' (remoto)' if j.get('isRemote') else '')
            out.append(dict(id=j.get('id', ''), titulo=j.get('title', ''), lugar=lugar,
                            actualizado=(j.get('publishedAt') or '')[:10], url=j.get('jobUrl', ''),
                            sueldo=comp, texto=j.get('descriptionPlain') or texto(j.get('descriptionHtml'))))
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('ats', choices=list(URLS))
    p.add_argument('empresa')
    p.add_argument('--filtro', default='')
    p.add_argument('--lugar', default='')
    p.add_argument('--detalle', default='')
    p.add_argument('--json', action='store_true')
    a = p.parse_args()
    jobs = normalizar(a.ats, get(URLS[a.ats].format(e=a.empresa)))
    if a.detalle:
        j = next((x for x in jobs if x['id'] == a.detalle), None)
        if not j:
            sys.exit(f'ERROR: no hay vacante con id {a.detalle}')
        print(f"# {j['titulo']}\n{j['lugar']} | {j['sueldo']} | {j['actualizado']}\n{j['url']}\n\n{j['texto']}")
        return
    f, l = a.filtro.lower(), a.lugar.lower()
    jobs = [j for j in jobs if f in j['titulo'].lower() and l in j['lugar'].lower()]
    if a.json:
        print(json.dumps([{k: v for k, v in j.items() if k != 'texto'} for j in jobs], ensure_ascii=False, indent=1))
        return
    print(f'{len(jobs)} vacantes')
    for j in jobs:
        print(f"- {j['titulo']} | {j['lugar']} | {j['sueldo'] or 'sin sueldo publicado'} | {j['actualizado'] or '-'} | id {j['id']} | {j['url']}")


if __name__ == '__main__':
    for _s in (sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding='utf-8')
        except Exception:
            pass
    main()
