# Architecture and semester evolution

## Current scaffold

The project is split into independently understandable parts:

- `frontend/` contains static HTML, CSS, and the reserved JavaScript entry point.
- `backend/` contains the Python `Product` model and `InventoryManager`.
- `data/inventory.json` is the sample catalog used by the inventory manager.
- `tests/` verifies inventory behavior and JSON persistence.

The storefront can be served as static files without running the Python
inventory code. The current storefront uses CSS illustrations and sample
catalog content; it is not connected to live inventory.

## AWS hosting direction

The static frontend is suitable for an AWS S3 static website bucket. For a
production-facing site, put CloudFront in front of the bucket for HTTPS,
caching, and a custom domain. Keep the bucket private when using CloudFront
Origin Access Control, and publish only frontend assets.

The Python inventory module is a local learning component, not an HTTP API.
If the storefront later needs live inventory, expose a separately deployed
service and define an explicit API contract rather than connecting browser
code directly to local JSON or Python files.

## Planned evolution

- CITP 110: extend the object-oriented inventory operations.
- CITP 140: grow automated unit-test coverage as business rules are added.
- Spring 2027 (CITW 165): add storefront interactions in `frontend/js/app.js`
  and connect them to a documented inventory API when one exists.
