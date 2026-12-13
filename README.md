# Pump4ABeat Bot Pro

Team assistant for Pump4ABeat / Kontinuity Healthiness & Wellness LLC: AI drafting
(grants, sponsor letters, promo, talking points), partner tracker, class schedule,
certification renewals and group quotes.

## Run it

```
pip install -r requirements.txt
streamlit run streamlit_app.py
```

Secrets go in `.streamlit/secrets.toml` (never committed, see `.gitignore`):

```
ANTHROPIC_API_KEY = "..."
APP_PASSWORD = "..."
```

## Flyer Maker

The Flyer Maker page draws event images (Instagram square and story sizes) in the brand
colors with the logo. The AI only suggests wording; the picture itself is drawn by
`flyer.py` from the exact text in the boxes, so dates and prices cannot be misspelled.
Colors, default contact details and layout are at the top of `flyer.py`. Fonts are Inter
(SIL Open Font License) in `assets/fonts/`.

## Where to change things

Everything the bot knows lives in `knowledge.py`:

- **Prices and group size**: `PRICE_EACH`, `PRICE_GROUP`, `GROUP_MIN` at the top. The
  quote page, dashboard and bot all read these, so change them in one place.
- **Clinical fact sheet**: `CLINICAL_FACTS`. Only text approved by David E. Cadet, RN
  goes here. The bot uses it as its only source for clinical specifics; while it is
  empty the bot keeps clinical content general and tags drafts `[RN REVIEW]`.
- **Organization facts, events, media**: `SYSTEM_PROMPT`.
- **One-click templates**: `TEMPLATES`.

Class dates are not typed into `knowledge.py`. The bot reads them from the Class
Schedule page, along with today's date.

## Data and privacy

- The roster, schedule and tracker are saved as JSON files next to the app. Streamlit
  Cloud wipes these when the app restarts, so export CSV backups until the data moves
  to a real store.
- This repository is public. `.gitignore` keeps secrets and saved data out of it. Do
  not use `git add -f` on those files.
- Renewal drafts send students' first names only to the AI.
