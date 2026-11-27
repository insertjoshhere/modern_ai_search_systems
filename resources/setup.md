# Environment setup

The labs target **Python 3.10+**.

## Quick start

```bash
# from the repository root
python -m venv .venv

# Windows (PowerShell)
.venv\Scripts\Activate.ps1
# macOS / Linux
# source .venv/bin/activate

pip install -r requirements.txt
```

## Notes

- Early eras (1–2) need only lightweight scientific Python (numpy, scipy).
- Later eras (3–5) add embedding, vector-index, and LLM-client libraries; those
  are pinned in `requirements.txt` as the labs are filled in.
- Where a lab needs a hosted model or API, it will say so and offer a local
  fallback where practical, so the core ideas stay runnable offline.
