# Liturgical Bulletin Generator

Automated tool that generates weekly Word (.docx) bulletins ("folletos de la misa") for a Lutheran church's Sunday service, following the historic one-year liturgical lectionary.

> **Note:** This project serves a Spanish-speaking Lutheran congregation in Mexico City, so all liturgical content (collects, prefaces, psalms, hymns) is in Spanish. Code, comments, and this documentation are in English.

## The problem

Every week, the pastor manually formats a multi-page bulletin containing the full order of service: confession, psalm introit, collect of the day, scripture readings, the Nicene Creed, the proper preface, and the entire communion liturgy — switching wording and formatting based on the liturgical season (e.g. Lent omits the Gloria in Excelsis and Alleluia).

This project automates that process: given a date, it looks up where it falls on the liturgical calendar and generates a fully formatted, print-ready .docx file with the correct seasonal text.

## Status

🚧 **Work in progress.** Core architecture is solid; data completion is ongoing. See [Roadmap](#roadmap).

## How it works

1. **Liturgical calendar calculation** — computes the date of Easter (computus) and derives every other moveable feast and Sunday name for a given year (Septuagesima, Lent Sundays, Trinity season, etc.)
2. **Propers lookup** — for each Sunday, pulls the correct introit psalm, collect, and preface text from `data/propers.json`
3. **Lectionary lookup** — pulls the assigned scripture readings from `data/lectionary.json`
4. **DOCX generation** — assembles everything into a formatted Word document, replicating the source liturgy book's conventions (red text for the presiding minister's lines, black for the congregation's responses, seasonal rubrics)

## Project structure

```
liturgia/
├── data/
│   ├── lectionary.json     # Scripture readings per Sunday
│   ├── propers.json        # Collects, prefaces, introits, suggested hymns per Sunday
│   └── psalter.json        # Full psalm texts with liturgical chant pointing (|)
├── generator/
│   └── docx_generator.py   # Builds the final .docx
├── liturgical/
│   ├── computus.py         # Easter date calculation
│   ├── liturgical_calendar.py  # Maps every date to its liturgical name
│   └── major_feasts.py
├── texts/                  # Fixed liturgical blocks (Creed, Confession, Sanctus, etc.)
├── main.py
└── generate_year.py        # Generates bulletins for an entire liturgical year
```

## Running it

```bash
pip install python-docx
python generate_year.py --year 2026
```

Generated files are saved to `output/`.

## Roadmap

- [ ] Complete the full psalter (currently ~6 of 32 needed psalms have liturgical-pointed text)
- [ ] Fill in real hymn assignments for all Sundays (currently showing seasonal hymn number ranges as suggestions)
- [ ] Add support for selecting the three-year (Revised Common Lectionary) cycle alongside the current one-year lectionary
- [ ] Automated tests for calendar edge cases (early/late Easter years)

## Tech stack

- Python 3
- [python-docx](https://python-docx.readthedocs.io/) for document generation
- Custom computus implementation for liturgical date calculation

## Background

Built for Iglesia Luterana San Pablo (Mexico City, Lutheran Synod of Mexico) to reduce the weekly manual formatting workload and ensure consistency with the printed liturgy book.
