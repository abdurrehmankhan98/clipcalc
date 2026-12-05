# ClipCalc

Free browser-based calculators and converters for video creators. Static HTML, CSS and JavaScript generated with Python; no runtime dependencies or file uploads.

## Build and preview

```sh
python3 build.py
python3 -m http.server 8000 --directory dist --bind 127.0.0.1
```

Open http://localhost:8000. Edit `build.py`, `style.css` and `timelapse.js`, then rebuild; `dist/` is generated output and is included for deployment.

## Deploy

Set `SITE_URL` and `CONTACT_EMAIL` in the configuration block of `build.py`, rebuild, and deploy `dist/` to a static host such as Cloudflare Pages or Netlify.

See `LAUNCH-PLAN.md` for the roadmap and `drafts/` for unpublished editorial outlines.

## Vercel

Import this repository with the repository root as the Root Directory. `vercel.json` serves the committed `dist/` directory with no remote build step. Run `python3 build.py` locally and commit the updated output whenever changing the generator or source assets. Pushing to the connected production branch triggers deployment.

## Regression checks

After rebuilding, run `node tests/regressions.cjs` (Node.js built-ins only). This executes the generated tool scripts with a minimal DOM harness and checks the QA input cases, subtitle output, and export button states. It does not replace browser layout or download testing.
