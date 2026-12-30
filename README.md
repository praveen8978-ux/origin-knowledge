# ORIGIN

Change one source, and see which sentences in your report still stand.

Reports cite sources, but nothing tells you when a source is later corrected or
retracted. ORIGIN aims to work out which sentences depend on which sources, then
show what still stands after a source changes.

**Status:** Phase 1 (test packs and labelled links). Nothing usable yet.

## Set up

You need Python 3.12 or newer and Git.

Windows PowerShell:

```powershell
git clone https://github.com/praveen8978-ux/origin-knowledge.git
cd origin-knowledge\backend
python -m venv .venv
.venv\Scripts\python -m pip install -e ".[dev]"
.venv\Scripts\python -m pytest
```

macOS or Linux:

```bash
git clone https://github.com/praveen8978-ux/origin-knowledge.git
cd origin-knowledge/backend
python3 -m venv .venv
.venv/bin/python -m pip install -e ".[dev]"
.venv/bin/python -m pytest
```

You should see `1 passed`.

## Project notes

- [Project state](docs/PROJECT_STATE.md): what is done and what comes next
- [Decisions](docs/DECISIONS.md): what was chosen, and why

## Licence

[MIT](LICENSE)
