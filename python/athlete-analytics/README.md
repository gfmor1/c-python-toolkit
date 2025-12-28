# Athlete Analytics (Python)

A small CLI app that manages a list of athletes (hockey players, basketball players, football players, swimmers),
persists them to a text file, and generates a few simple charts.

This repo is intentionally simple and beginner-friendly, but it is organized like a real project:
- no global mutable state for core data
- predictable file I/O helpers
- `python -m ...` entrypoint
- basic smoke tests

## Features
- Load athletes from a text file (`data/athletes.txt` by default)
- Display basic stats and search athletes by name
- Save athletes back to a file (overwrites)
- Chart views using matplotlib

## Project structure
```
data/                  sample dataset
src/athlete_analytics/  application code
tests/                 basic tests
```

## Setup (Windows / macOS / Linux)
Create a virtual environment and install dependencies:

```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

pip install -r requirements.txt

# Optional (recommended): install the package in editable mode
pip install -e .
```

## Run
From the project root:

```bash
python -m athlete_analytics

Or (without installing):

```bash
python main.py
```
```

When prompted, press Enter to load the default file: `data/athletes.txt`.

## Data format
Each line starts with an athlete type, then comma-separated values. Example:

```
HockeyPlayer: Liam Carter,27,Canada,3500000,Forward,25,CCM,10
Swimmer: Ava Thompson,23,Freestyle,USA,250000,52.3
BasketballPlayer: Darius Green,30,Brooklyn Sparks,7,USA,,Under Armour,0.41,5
FootballPlayer: Isaiah Bennett,28,Miami Wave,7,USA,,,16,3300
```

Empty fields are allowed.

## Tests
```bash
python -m unittest discover -s tests
```

## Notes
If you're publishing this publicly, remove any course identifiers or instructor-provided assets.


## Name search
- Athlete Info supports case-insensitive and partial name matching (e.g., `crosby` matches `Sidney Crosby`).
