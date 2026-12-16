# Cloud Retail Portfolio

A semester-by-semester retail application scaffold. The static storefront is
separate from the Python inventory model so the frontend can be hosted
independently on AWS S3.

## Project layout

- `frontend/` — storefront HTML, responsive CSS, and a JavaScript placeholder
- `backend/` — Python inventory model
- `data/inventory.json` — sample product catalog
- `tests/` — unit tests for inventory operations
- `docs/architecture.md` — deployment and project-evolution notes

## Run the tests

From the project root:

```bash
python -m unittest discover -s tests -v
```

## Preview the storefront

Open `frontend/index.html` directly in a browser, or serve the project root
with a local static file server and visit `/frontend/`.

The storefront is currently static. Future frontend interactivity is reserved
for Spring 2027 (CITW 165).
