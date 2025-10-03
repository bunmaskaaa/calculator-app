# Arithmo — Modular Calculator (Python)

CLI calculator demonstrating **Strategy, Factory, Observer, Memento, Facade** patterns.  
Uses **pandas** for history persistence and **dotenv** for config.  
Full **pytest** suite with **100% coverage**; GitHub Actions CI enforces coverage.

## Commands
- Expressions: `[a] [op] [b]` e.g. `5 + 2`, `9 root 2`, `2 ^ 8`
- `help`, `history`, `clear`, `undo`, `redo`, `save`, `load`, `exit`

## Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt