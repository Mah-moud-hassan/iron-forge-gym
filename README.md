# IRON FORGE — Gym Website

A 3-page gym website built with **Python + Flask**, in a dark sporty
black-and-gold design.

## Pages

| Route       | Content                                                        |
|-------------|----------------------------------------------------------------|
| `/`         | Gym name **IRON FORGE**, slogan *Forge Your Strength*, and links to Classes and Trainers |
| `/classes`  | 4 classes (Strength Training, Cardio Blast, Yoga Flow, Boxing Conditioning) with their days and times |
| `/trainers` | 3 trainers with each one's specialty                           |

Every sub-page has a **Back to Home** link, and the top navigation
bar is present on all pages.

## Design

**Design B — Dark Sporty Energy:** black background (`#111111`),
vivid gold accent (`#FFC400`), bold italic uppercase headings,
skewed buttons, and gold-striped cards. No external images or CDN
dependencies — pure CSS.

## Project structure

```
iron-forge-gym/
├── app.py                  # Flask app: routes + classes/trainers data
├── templates/
│   ├── base.html           # Shared layout (nav + footer)
│   ├── home.html
│   ├── classes.html
│   └── trainers.html
├── static/css/style.css
├── tests/test_routes.py
├── requirements.txt
└── START_GYM.bat           # Double-click launcher for Windows
```

## How to run

**Easy way (Windows):** double-click `START_GYM.bat`.

**Manual way:**

```bash
pip install -r requirements.txt
python app.py
```

Then open <http://127.0.0.1:5003> — Home, then `/classes` and
`/trainers`. (Port 5003 avoids clashing with other Flask projects.)

## Tests

```bash
python tests/test_routes.py
```
