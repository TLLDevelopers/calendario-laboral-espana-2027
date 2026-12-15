# Calendario laboral de España 2027 · Spain 2027 public holidays

**Español** · [English below](#english)

Festivos laborales de 2027 de las 17 comunidades autónomas, Ceuta y Melilla en **JSON, CSV e .ics**, transcritos del anexo de la [Resolución de 8 de octubre de 2026, de la Dirección General de Trabajo (BOE-A-2026-21254, BOE de 13/10/2026)](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-21254).

- Versión `1.0.0`, revisada el **15/12/2026**: las 35 filas del anexo se compararon con el XML oficial del BOE (fecha, nombre y comunidades), sin ninguna diferencia (`python scripts/validate.py --boe`).
- Licencia **[CC BY 4.0](LICENSE)**. Cita sugerida: **«Datos: Workrono (workrono.com)»**, con enlace a <https://workrono.com/calendario-laboral-2027/datos/>.
- **No incluye festivos locales** (hasta dos por municipio): los fija cada ayuntamiento y se publican en el boletín de la comunidad o de la provincia. No se añadirán hasta que estén publicados oficialmente y contrastados con su boletín.
- Página con la descarga, el widget para insertar el calendario en tu web (sin cookies ni rastreo) y el registro de cambios: <https://workrono.com/calendario-laboral-2027/datos/>.

## Ficheros

| Ruta | Contenido |
|---|---|
| `data/festivos-2027.json` | Todas las comunidades y los festivos nacionales |
| `data/festivos-2027.csv` | Todas las comunidades, una fila por festivo |
| `data/json/<comunidad>.json`, `data/csv/<comunidad>.csv` | Una comunidad; `nacional` = los 8 festivos nacionales no sustituibles |
| `data/ics/<comunidad>.ics`, `data/ics/nacional.ics` | Calendario para Google Calendar, Outlook y Apple Calendar |

Comunidades (`slug`): `andalucia`, `aragon`, `asturias`, `baleares`, `canarias`, `cantabria`, `castilla-la-mancha`, `castilla-y-leon`, `cataluna`, `extremadura`, `galicia`, `madrid`, `murcia`, `navarra`, `pais-vasco`, `la-rioja`, `comunitat-valenciana`, `ceuta`, `melilla`.

## Campos

| Campo | Significado |
|---|---|
| `date` | Fecha ISO 8601 (AAAA-MM-DD) |
| `weekday` | Día de la semana en español |
| `name` | Nombre de la fiesta como lo escribe el anexo |
| `type` | `national_fixed` (nacional no sustituible), `national_not_substituted` (nacional que la comunidad mantiene sin sustituir), `regional` (propia de la comunidad) o `island` (fiesta de cada isla de Canarias, nota 1 del anexo) |
| `note` | Aclaración: isla, o la sustitución del Lunes de Pascua por el 17 de junio en el Valle de Arán (nota 2 del anexo) |

El CSV usa UTF-8 y coma como separador; cabecera: `community_slug,community,date,weekday,name,type,note`.

## Uso rápido

```bash
curl -s https://raw.githubusercontent.com/TLLDevelopers/calendario-laboral-espana-2027/main/data/json/madrid.json
python scripts/validate.py          # JSON == CSV
python scripts/validate.py --boe    # además, compara con el XML del BOE (necesita red)
```

Widget (un `iframe` sin JavaScript, cookies ni peticiones a terceros; el pie enlaza a «Workrono», como pide la licencia):

```html
<iframe src="https://workrono.com/embed/calendario-laboral-2027/madrid.html" title="Festivos laborales 2027: Madrid"
        width="100%" height="1056" style="border:0;max-width:640px" loading="lazy"></iframe>
```

## Correcciones

Si ves un dato errado, abre una *issue* con la fuente oficial. Un error se corrige el mismo día, sube la versión y se anota en la página de datos.

---

## English

Spanish 2027 public (labour) holidays for the 17 autonomous communities plus Ceuta and Melilla, as **JSON, CSV and .ics**, transcribed from the annex of the [Resolution of 8 October 2026 of the Directorate-General of Labour (BOE-A-2026-21254, published 13/10/2026)](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-21254).

- Version `1.0.0`, checked on **15 Dec 2026**: all 35 rows of the annex were compared with the official BOE XML (date, name, communities) with zero differences (`python scripts/validate.py --boe`).
- Licence **[CC BY 4.0](LICENSE)**. Suggested credit: **"Datos: Workrono (workrono.com)"**, linking to <https://workrono.com/calendario-laboral-2027/datos/>.
- **Municipal (local) holidays are not included.** Each town sets up to two per year, published in the regional or provincial official bulletin. They will only be added once officially published and checked against that bulletin.
- Download page, embeddable widget (no cookies, no tracking, no third-party requests) and changelog: <https://workrono.com/calendario-laboral-2027/datos/> (Spanish).

Files: see the table above. Fields: `date` (ISO 8601), `weekday` (Spanish), `name` (as written in the annex), `type` (`national_fixed`, `national_not_substituted`, `regional`, `island`), `note`. CSV is UTF-8, comma-separated.

`national_fixed` = national holiday that cannot be replaced; `national_not_substituted` = national holiday that the community has kept; `regional` = the community's own; `island` = the Canary Islands' per-island holiday (annex note 1).

Found a mistake? Open an issue with the official source. Errors are fixed the same day, the version is bumped and the change is logged on the data page.
