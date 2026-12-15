"""Valida los datos: JSON y CSV coinciden entre si y (con --boe) con el XML oficial del BOE.

Uso:
    python scripts/validate.py          # JSON == CSV, filas y orden
    python scripts/validate.py --boe    # ademas, descarga el XML del BOE y compara fecha, nombre y comunidades

Solo usa la biblioteca estandar de Python 3.9+.
"""
import csv
import html
import json
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOE_XML = "https://www.boe.es/diario_boe/xml.php?id=BOE-A-2026-21254"
COLS = ["andalucia", "aragon", "asturias", "baleares", "canarias", "cantabria", "castilla-la-mancha", "castilla-y-leon",
        "cataluna", "extremadura", "galicia", "madrid", "murcia", "navarra", "pais-vasco", "la-rioja", "comunitat-valenciana",
        "ceuta", "melilla"]
MONTHS = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio", "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"]


def load():
    data = json.loads((ROOT / "data" / "festivos-2027.json").read_text(encoding="utf-8"))
    with open(ROOT / "data" / "festivos-2027.csv", encoding="utf-8", newline="") as f:
        rows = list(csv.reader(f))
    return data, rows


def check_json_csv(data, rows):
    errors = []
    expected = [[c["slug"], c["name"], h["date"], h["weekday"], h["name"], h["type"], h["note"]]
                for c in data["communities"] for h in c["holidays"]]
    if rows[0] != ["community_slug", "community", "date", "weekday", "name", "type", "note"]:
        errors.append("cabecera del CSV inesperada")
    if rows[1:] != expected:
        errors.append("el CSV global no coincide con el JSON global")
    for c in data["communities"]:
        j = json.loads((ROOT / "data" / "json" / f"{c['slug']}.json").read_text(encoding="utf-8"))
        with open(ROOT / "data" / "csv" / f"{c['slug']}.csv", encoding="utf-8", newline="") as f:
            r = list(csv.reader(f))[1:]
        if j["holidays"] != c["holidays"]:
            errors.append(f"{c['slug']}: JSON por comunidad distinto del global")
        if [x[2] for x in r] != [h["date"] for h in c["holidays"]]:
            errors.append(f"{c['slug']}: CSV por comunidad distinto del JSON")
    return errors


def boe_rows():
    xml = urllib.request.urlopen(BOE_XML, timeout=30).read().decode("utf-8")
    cur, out = 0, []
    for tr in re.findall(r"<tr.*?</tr>", xml, re.S)[1:]:
        cells = [html.unescape(re.sub(r"<[^>]+>", "", c)).strip() for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", tr, re.S)]
        if cells and cells[0] in MONTHS:
            cur = MONTHS.index(cells[0]) + 1
            continue
        m = re.match(r"(\d+)\s+(.*?)\.?\s*(\(\d\))?\.?$", cells[0]) if cells else None
        if not m or not cur:
            continue
        marks = {c: v for c, v in zip(COLS, cells[1:]) if v in ("*", "**", "***")}
        out.append((f"2027-{cur:02d}-{int(m.group(1)):02d}", m.group(2).strip().rstrip("."), marks))
    return out


def check_boe(data):
    errors = []
    boe = boe_rows()
    for slug in COLS:
        want = sorted((d, n) for d, n, marks in boe if slug in marks)
        comm = next(c for c in data["communities"] if c["slug"] == slug)
        have = sorted((h["date"], h["name"].rstrip(".")) for h in comm["holidays"] if h["type"] != "island")
        if want != have:
            errors.append(f"{slug}: distinto del BOE\n  BOE:   {want}\n  datos: {have}")
    print(f"BOE: {len(boe)} filas leidas")
    return errors


if __name__ == "__main__":
    data, rows = load()
    errs = check_json_csv(data, rows)
    if "--boe" in sys.argv:
        errs += check_boe(data)
    if errs:
        print("\n".join(errs))
        sys.exit(1)
    print("OK: JSON y CSV coinciden" + (" y con el BOE" if "--boe" in sys.argv else ""))
