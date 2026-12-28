# IRON FORGE — Gym Website (Next.js)

A 3-page gym website built with **Next.js (App Router) + React**, in a
dark sporty black-and-gold design. This is the Next.js version of the
IRON FORGE assignment — no Flask, no plain HTML files.

## Pages

| Route       | Content                                                        |
|-------------|----------------------------------------------------------------|
| `/`         | Gym name **IRON FORGE**, slogan *Forge Your Strength*, and links to Classes and Trainers |
| `/classes`  | 4 classes (Strength Training, Cardio Blast, Yoga Flow, Boxing Conditioning) with their days and times |
| `/trainers` | 3 trainers with each one's specialty                           |

Every sub-page has a **Back to Home** link, and the top navigation
bar is present on all pages (the active page is highlighted).

## Design

**Design B — Dark Sporty Energy:** black background (`#111111`),
vivid gold accent (`#FFC400`), bold italic uppercase headings,
skewed buttons, and gold-striped cards. No external images or CDN
dependencies — pure CSS in `app/globals.css`.

## Project structure

```
iron-forge-next/
├── app/
│   ├── layout.js          # Root layout: nav + footer for every page
│   ├── page.js            # Home page (/)
│   ├── classes/page.js    # Classes page (/classes)
│   ├── trainers/page.js   # Trainers page (/trainers)
│   └── globals.css        # All styling (black + gold)
├── components/
│   └── Nav.jsx            # Top navigation (highlights the active page)
├── lib/
│   └── data.js            # Classes and trainers data
├── package.json
└── START_GYM.bat          # Double-click launcher for Windows
```

## How to run

You need **Node.js** installed (from <https://nodejs.org>).

**Easy way (Windows):** double-click `START_GYM.bat` inside the
project folder. It installs the packages the first time, starts the
dev server, and opens the site in your browser. Keep its window open
while using the site.

**Manual way:**

```bash
npm install
npm run dev
```

Then open <http://127.0.0.1:5003> — Home, then `/classes` and
`/trainers`. (Port 5003 is set in `package.json` so it never clashes
with other course projects.)

**Production build:**

```bash
npm run build
npm start
```
