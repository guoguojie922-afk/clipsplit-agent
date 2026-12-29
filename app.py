#!/usr/bin/env python3
"""ClipSplit web UI (Python stdlib only, no build step).

    python app.py            # http://localhost:8765

Type a split instruction, preview the exact payouts, then execute on
Stellar testnet with a fresh Friendbot-funded agent wallet and get the
transaction hash + explorer link back. Testnet only; no real funds.
"""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

from stellar_sdk import Keypair

from clipsplit.agent import parse_instruction
from clipsplit.split import compute_payouts
from clipsplit.stellar_client import execute_split, fund_with_friendbot

PAGE = Path(__file__).parent / "static" / "index.html"


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):  # keep console clean
        pass

    def _send(self, code, body, content_type="application/json"):
        data = body if isinstance(body, bytes) else body.encode()
        self.send_response(code)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path in ("/", "/index.html"):
            self._send(200, PAGE.read_bytes(), "text/html; charset=utf-8")
        else:
            self._send(404, json.dumps({"error": "not found"}))

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        try:
            payload = json.loads(self.rfile.read(length) or b"{}")
            plan = parse_instruction(payload.get("instruction", ""))
            # Fresh demo wallets per run so anyone can try it with zero setup.
            wallets = {name.strip().lower(): Keypair.random()
                       for name, _ in plan.shares}
            payees = plan.bind({r: kp.public_key for r, kp in wallets.items()})
            payouts = compute_payouts(plan.total_xlm, payees)
            result = {
                "video_id": plan.video_id,
                "total_xlm": str(plan.total_xlm),
                "payouts": [
                    {"name": p.name, "address": p.address,
                     "percent": str(p.percent), "amount_xlm": p.xlm}
                    for p in payouts
                ],
            }
            if self.path == "/api/execute":
                agent = Keypair.random()
                fund_with_friendbot(agent.public_key)
                result["receipt"] = execute_split(agent.secret, payouts, plan.memo())
            elif self.path != "/api/preview":
                return self._send(404, json.dumps({"error": "not found"}))
            self._send(200, json.dumps(result))
        except Exception as exc:  # surface validation errors to the UI
            self._send(400, json.dumps({"error": str(exc)}))


if __name__ == "__main__":
    print("ClipSplit UI on http://localhost:8765 (Stellar testnet)")
    HTTPServer(("127.0.0.1", 8765), Handler).serve_forever()
