"""Convierte la respuesta de ZohoSprints_GetLogHours (proyecto CLA) en las filas del dashboard.

Uso: python3 build.py <pagina1.json> [<pagina2.json> ...] <salida.json>
Lee items.json (junto a este script): itemId -> [nombre de tarea, epicId]. epicId vacio = tarea sin epic.
"""
import html
import json
import pathlib
import re
import sys
from datetime import datetime, timedelta, timezone

BOG = timezone(timedelta(hours=-5))
EPIC = {"61978000001252003": "01", "61978000001252002": "02", "": "00"}  # 00 = Sin epic
ITEMS = json.loads((pathlib.Path(__file__).parent / "items.json").read_text(encoding="utf-8"))
FRANJA = re.compile(r"\(\s*(\d{1,2}):(\d{2})\s*([ap])?\.?\s*m?\.?\s*(?:a|-|–)\s*"
                    r"(\d{1,2}):(\d{2})\s*([ap])?\.?\s*m?\.?\s*\)", re.I)


def local(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone(BOG)


def limpiar(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s or ""))).strip()


def franja_nota(nota):
    """Franja escrita en la descripcion, en minutos del dia: (15:00 a 16:00), (10:30 a 11:30 am)."""
    m = FRANJA.search(nota)
    if not m:
        return None
    h1, m1, a1, h2, m2, a2 = m.groups()
    h1, m1, h2, m2 = int(h1), int(m1), int(h2), int(m2)
    a1, a2 = (a1 or "").lower(), (a2 or "").lower()
    h24 = lambda h, a: h % 12 + 12 if a == "p" else (h % 12 if a == "a" else h)
    fin = h24(h2, a2) * 60 + m2
    ini = h24(h1, a1 or a2) * 60 + m1
    if not a1 and a2 == "p" and ini >= fin:  # (11:30 a 12:30 pm)
        ini = h1 * 60 + m1
    return (ini, fin) if ini < fin < 1440 else None


def main(entradas, salida):
    filas, sin_mapear, avisos = {}, {}, []
    for ruta in entradas:
        data = json.loads(pathlib.Path(ruta).read_text(encoding="utf-8"))["data"]
        personas = data["userDisplayName"]
        for x in data["logs"]:
            horas = round(int(x["logTime"]) / 3.6e6, 2)
            nota = limpiar(x["logNotes"])
            inicio = fin = origen = ""
            # logDate es el fin del dia local en UTC: se resta un segundo antes de convertir
            fecha = (local(x["logDate"]) - timedelta(seconds=1)).strftime("%Y-%m-%d")
            if x["starttime"] != "-1" and x["endtime"] != "-1":
                a, b = local(x["starttime"]), local(x["endtime"])
                fecha, inicio, origen = a.strftime("%Y-%m-%d"), a.strftime("%H:%M"), "cronómetro"
                fin = b.strftime("%H:%M") if b.date() == a.date() else "23:59"
                reloj = (b - a).total_seconds() / 3600
                if reloj - horas > 4:
                    avisos.append(f"{fecha} {personas[x['Owner']]}: {horas} h registradas en {reloj:.1f} h de reloj")
            else:
                f = franja_nota(nota)
                if f:
                    inicio, fin = ("%02d:%02d" % divmod(t, 60) for t in f)
                    origen = "nota"
            item = ITEMS.get(x["logEntityId"])
            if not item or item[1] not in EPIC:
                clave = (x["logEntityId"] or "log general", item[1] if item else "")
                sin_mapear.setdefault(clave, []).append(horas)
                continue
            filas[x["logId"]] = {
                "id": x["logId"], "person": personas[x["Owner"]], "date": fecha, "start": inicio, "end": fin,
                "hours": horas, "epic": EPIC[item[1]], "task": item[0], "billable": int(x["billableType"] == 1),
                "origin": origen, "notes": nota[:240],
            }
    rows = sorted(filas.values(), key=lambda r: (r["date"], r["person"], r["start"]))
    meta = [
        {"type": "text", "text": "Origen: Zoho Sprints, proyecto CLA (61978000001248272). Zona horaria: America/Bogota. "
                                 "La franja sale del cronómetro o de la hora escrita en la descripción; si no hay, queda sin hora."},
        {"type": "code", "text": pathlib.Path(__file__).read_text(encoding="utf-8")},
    ]
    pathlib.Path(salida).write_text(json.dumps({"rows": rows, "meta": meta}, ensure_ascii=False), encoding="utf-8")
    print(f"{len(rows)} filas, {sum(r['hours'] for r in rows):.2f} h, {rows[0]['date']} a {rows[-1]['date']}" if rows else "0 filas")
    for (item, epic), hs in sin_mapear.items():
        print(f"SIN MAPEAR item {item} epic {epic or '-'}: {len(hs)} logs, {sum(hs):.2f} h")
    for a in avisos:
        print("TIMER LARGO", a)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    main(sys.argv[1:-1], sys.argv[-1])
