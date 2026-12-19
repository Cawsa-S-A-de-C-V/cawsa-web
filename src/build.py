"""Builds the CAWSA site in Spanish (root) and English (/en/).
Edit the text in content_es.py / content_en.py, then run: python3 build.py
Output goes to ./dist
"""
import os, shutil, html
from content_es import T as ES
from content_en import T as EN

OUT = "dist"
PAGES = ["home", "permits", "contact", "ptar"]
WA = "https://wa.me/529932183205"
MAP = "https://www.google.com/maps/search/?api=1&query=Planta+CAWSA+SA+de+CV+C%C3%A1rdenas+Tabasco"
WA_SVG = '<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.6a10.6 10.6 0 0 1-5.4-1.5l-.4-.2-3.9 1 1-3.8-.2-.4A10.6 10.6 0 1 1 16 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7.1a8.7 8.7 0 0 1-4.3-3.8c-.3-.6.3-.5.9-1.7.1-.2 0-.4 0-.5l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.6 3.6 0 0 0-1.1 2.7 6.3 6.3 0 0 0 1.3 3.3 14.4 14.4 0 0 0 5.5 4.9c2 .9 2.8 1 3.9.8a3.3 3.3 0 0 0 2.1-1.5 2.7 2.7 0 0 0 .2-1.5c-.1-.2-.3-.3-.6-.4z"/></svg>'

def e(s): return html.escape(s)

def page(lang, T, key):
    root = "" if lang == "es" else "../"
    other = "en/" if lang == "es" else "../"
    O = EN if lang == "es" else ES
    nav = "".join(
        f'<a href="{T["slug"][k]}"{" aria-current=page" if k == key else ""}>{e(T["nav"][k])}</a>' for k in PAGES)
    sw = (f'<div class="lang" aria-label="{e(T["langlabel"])}">'
          f'<a href="{"" if lang=="es" else other}{ES["slug"][key] if lang=="en" else ""}"'
          f'{" aria-current=page" if lang=="es" else ""} hreflang="es" lang="es">ES</a>'
          f'<a href="{other if lang=="es" else ""}{EN["slug"][key] if lang=="es" else ""}"'
          f'{" aria-current=page" if lang=="en" else ""} hreflang="en" lang="en">EN</a></div>')
    # fix switcher hrefs simply
    es_href = (ES["slug"][key]) if lang == "es" else ("../" + ES["slug"][key])
    en_href = ("en/" + EN["slug"][key]) if lang == "es" else EN["slug"][key]
    sw = (f'<div class="lang" role="group" aria-label="{e(T["langlabel"])}">'
          f'<a href="{es_href}" hreflang="es" lang="es"{" aria-current=page" if lang=="es" else ""}>ES</a>'
          f'<a href="{en_href}" hreflang="en" lang="en"{" aria-current=page" if lang=="en" else ""}>EN</a></div>')
    body = T["pages"][key](root)
    F = T["footer"]
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(T["title"][key])}</title>
<meta name="claude:search" content="Company website for CAWSA S.A. de C.V., a special and hazardous waste treatment plant in Tabasco, Mexico. Visitors read about its services, permits, wastewater treatment and contact details, in Spanish or English. Dark green and charcoal corporate site with photo banners.">
<meta name="description" content="{e(T["desc"][key])}">
<link rel="alternate" hreflang="es" href="{es_href}"><link rel="alternate" hreflang="en" href="{en_href}">
<link rel="icon" href="{root}img/favicon.ico" sizes="48x48"><link rel="icon" href="{root}img/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="{root}img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@600;700;800&family=Noto+Sans:wght@400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}style.css">
</head>
<body>
<header><div class="wrap">
<a class="brand" href="{T["slug"]["home"]}"><img src="{root}img/logo.svg" alt="" width="110" height="110">CAWSA</a>
<nav aria-label="{e(T["navlabel"])}">{nav}</nav>
{sw}
</div></header>
<main>
{body}
</main>
<footer><div class="wrap">
<div><b>CAWSA S.A. de C.V.</b><p>{e(F["about"])}</p></div>
<div><b>{e(F["contact"])}</b><p><a href="mailto:informes@cawsa.com.mx">informes@cawsa.com.mx</a></p><p>{e(F["callswa"])}: <a href="tel:+529932183205">993 218 3205</a></p><p>{e(F["calls"])}: <a href="tel:+529931871258">993 187 1258</a></p></div>
<div><b>{e(F["pages"])}</b>{"".join(f'<p><a href="{T["slug"][k]}">{e(T["nav"][k])}</a></p>' for k in PAGES)}</div>
<p class="legal">© {F["year"]} CAWSA S.A. de C.V. · {e(F["iso"])}</p>
</div></footer>
<a class="wa" href="{WA}" aria-label="WhatsApp 993 218 3205">{WA_SVG}</a>
</body>
</html>
"""

def main():
    if os.path.exists(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT + "/en")
    shutil.copytree("img", OUT + "/img")
    shutil.copy("style.css", OUT + "/style.css")
    for lang, T, base in [("es", ES, OUT), ("en", EN, OUT + "/en")]:
        for k in PAGES:
            with open(f'{base}/{T["slug"][k]}', "w", encoding="utf-8") as f:
                f.write(page(lang, T, k))
    print("built", sorted(os.listdir(OUT)), sorted(os.listdir(OUT + "/en")))

if __name__ == "__main__":
    main()
