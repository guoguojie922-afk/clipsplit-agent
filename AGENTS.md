# How to run (for judges / agents)

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python demo.py                              # end-to-end testnet demo, prints tx hash
.venv/bin/python app.py                               # web UI at http://localhost:8765
.venv/bin/python -m unittest discover -s tests -v     # 9 offline tests
```

No env vars, API keys or real funds needed — Stellar testnet + Friendbot only.
Evidence transactions are listed in EVIDENCE.md.
