# ClipSplit Agent 🎬

**Tell your AI assistant how a video's revenue splits. It pays every collaborator in one atomic Stellar transaction.**

Short-video creators rarely work alone: a creator, an editor, a camera operator, sometimes a guest. When a video earns money, splitting it today means spreadsheets, screenshots, and a chain of manual transfers where someone always gets paid last — or not at all. ClipSplit turns that into one sentence to an AI assistant:

```
split 120 XLM for video day4-fitness: creator 50%, editor 30%, camera 20%
```

The agent parses the instruction, resolves each role to a wallet in the creator's address book, computes exact payouts, and settles **all of them in a single Stellar transaction** (one operation per payee). The split is atomic: everyone is paid, or nobody is. The transaction memo (`clipsplit:day4-fitness`) ties the payout to the video forever, so any collaborator can audit it on a public explorer — no trust in the creator's spreadsheet required.

Built for **Stellar Hacks: Full Orbit** (agent payments × creator economy). Runs on Stellar **testnet** with free Friendbot XLM — no real funds, no API keys, no sign-up.

## Verified on Stellar testnet

| Demo | Transaction | Result |
|---|---|---|
| CLI: 120 XLM split 50/30/20 (creator/editor/camera) | [`9040b689…6b90e`](https://stellar.expert/explorer/testnet/tx/9040b6892a2df6481dbd625be764f8eec2cb2be3ed3f0dd7f0775feb8e86b90e) | ✅ ledger 6411298, 3 ops, memo `clipsplit:day4-fitness` |
| Web UI: 50 XLM split 70/30 | [`a03e0dcd…470ce`](https://stellar.expert/explorer/testnet/tx/a03e0dcdb0103c37f6e281c90190d9251c8a621b82fa1af4d8827d826ac470ce) | ✅ ledger 6411304, 2 ops, memo `clipsplit:ui-demo` |

Full evidence (accounts, balances, Horizon links): [EVIDENCE.md](EVIDENCE.md) ·
60-second demo video: [demo.mp4](demo.mp4) (1920×1080, problem → instruction →
live testnet run → Web UI → evidence)

## How to run

Requires Python 3.10+. One command runs the whole demo end-to-end:

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python demo.py
```

`demo.py` creates a fresh agent wallet + three collaborator wallets, funds the agent via Friendbot, parses the instruction above, submits **one** transaction with three payout operations, then verifies every balance on Horizon and writes `receipt.json`. Expected output ends with:

```
RESULT: SUCCESS — split settled atomically on Stellar testnet
```

Web UI (stdlib only, no build step):

```bash
.venv/bin/python app.py     # open http://localhost:8765
```

Type an instruction, **Preview split** to see exact payouts, **Execute on Stellar testnet** to settle it and get the explorer link. The UI is a single dark page: instruction box at the top, payout table (role / share / amount / wallet) below, and a green receipt card with the transaction hash and Stellar Expert link after execution.

Tests (offline, no network):

```bash
.venv/bin/python -m unittest discover -s tests -v   # 9 tests
```

No environment variables or secrets are needed. Demo secret keys are written to `.demo_keys.json` (git-ignored, testnet-only) so you can inspect the wallets.

## Architecture

```mermaid
flowchart LR
    A["Creator instruction<br/>'split 120 XLM for video day4-fitness:<br/>creator 50%, editor 30%, camera 20%'"] --> B["agent.py<br/>deterministic parser<br/>+ address book"]
    B --> C["split.py<br/>exact stroop arithmetic<br/>(Decimal, no floats)"]
    C --> D["stellar_client.py<br/>one tx, N operations<br/>payment or create_account"]
    D --> E["Stellar testnet<br/>Horizon API"]
    E --> F["Receipt: tx hash + explorer link<br/>memo = clipsplit:&lt;video-id&gt;"]
```

- **`clipsplit/agent.py`** — parses natural-language instructions into a validated `SplitPlan` and binds role names to wallet addresses. Parsing is deterministic on purpose: an assistant that moves money must never improvise numbers. An LLM front-end can generate the instruction, but the plan is always validated here before signing.
- **`clipsplit/split.py`** — money math in integer stroops (1 XLM = 10⁷ stroops) with `Decimal` percentages. Rounding remainder goes to the first payee (the creator), so payouts always sum **exactly** to the total — verified by tests including 33.33/33.33/33.34 splits.
- **`clipsplit/stellar_client.py`** — builds one transaction with one operation per payee: `payment` for existing accounts, `create_account` for a collaborator's brand-new wallet (onboarding and payout in the same atomic step). Submits via Horizon testnet and returns a receipt.
- **`demo.py` / `app.py`** — CLI demo and web UI sharing the same core.

## Why Stellar

- **Atomic multi-operation transactions** are the whole product: a revenue split that can't half-settle. On most chains this needs a smart contract; on Stellar it's native.
- **~5-second finality and sub-cent fees** make per-video micro-splits (even a few dollars of ad revenue) economical.
- **Memos** give every payout a permanent, public link to the video it came from — built-in audit trail for collaborators.
- **Account creation in the same transaction** means a new editor doesn't need to pre-fund a wallet before their first payout.

## Honest scope

What works today: instruction parsing, exact split math, atomic testnet settlement, balance verification, web UI, tests. What's next (not in this submission): mainnet USDC payouts, a persistent address book, Soroban escrow for "pay when the video hits X views", and platform revenue webhooks. The demo generates fresh wallets per run so judges need zero setup; a production deployment would sign with the creator's own wallet (e.g. Freighter/Varial) instead.

## License

MIT — see [LICENSE](LICENSE).
