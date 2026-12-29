# DoraHacks Submission — Stellar Hacks: Full Orbit

> Deadline: 2026-12-29 20:00 UTC (Beijing 2026-12-30 04:00).
> Event: https://dorahacks.io/hackathon/stellar-hacks-full-orbit/detail

## Project name

ClipSplit Agent

## Tagline (one line)

Tell your AI assistant how a video's revenue splits — it pays every collaborator in one atomic Stellar transaction.

## Description (paste into DoraHacks)

Short-video creators rarely work alone: a creator, an editor, a camera operator, sometimes a guest. When a video earns money, splitting it today means spreadsheets, screenshots, and a chain of manual transfers where someone always gets paid last — or not at all.

ClipSplit Agent turns that into one sentence to an AI assistant: "split 120 XLM for video day4-fitness: creator 50%, editor 30%, camera 20%". The agent parses the instruction, resolves each role to a wallet in the creator's address book, computes exact payouts in integer stroops (Decimal percentages, remainder to the creator, always summing exactly to the total), and settles everyone in a single Stellar transaction — one operation per payee. The split is atomic: everyone is paid, or nobody is. New collaborators' wallets are created and funded in the same transaction, so onboarding and first payout are one step. The transaction memo (clipsplit:<video-id>) permanently ties the payout to the video, so any collaborator can audit it on a public explorer instead of trusting a spreadsheet.

Why Stellar: atomic multi-operation transactions make "can't half-settle" native without a smart contract; ~5-second finality and sub-cent fees make per-video micro-splits economical; memos provide a built-in audit trail. This connects two 2026 mixtape tracks — agent payments and the creator economy.

Verified live on Stellar testnet (free Friendbot XLM, no real funds):
- CLI demo, 120 XLM split 50/30/20: tx 9040b6892a2df6481dbd625be764f8eec2cb2be3ed3f0dd7f0775feb8e86b90e (ledger 6411298, 3 operations, balances verified on Horizon)
- Web UI demo, 50 XLM split 70/30: tx a03e0dcdb0103c37f6e281c90190d9251c8a621b82fa1af4d8827d826ac470ce (ledger 6411304)
- Explorer: https://stellar.expert/explorer/testnet/tx/9040b6892a2df6481dbd625be764f8eec2cb2be3ed3f0dd7f0775feb8e86b90e

Run it in one command (Python 3.10+, no API keys): `python3 -m venv .venv && .venv/bin/pip install -r requirements.txt && .venv/bin/python demo.py` — or launch the web UI with `.venv/bin/python app.py`. 9 offline unit tests cover split math and instruction parsing.

Honest scope: testnet XLM today; next steps are mainnet USDC payouts, a persistent address book, Soroban escrow for view-milestone payouts, and platform revenue webhooks. The demo generates fresh wallets per run so judges need zero setup; production would sign with the creator's own wallet.

## Tech stack / tags

Stellar testnet, Horizon API, Friendbot, Python, stellar-sdk, AI agent payments, creator economy

## Track / category (select in DoraHacks)

Agent payments × creator economy (Stellar Hacks: Full Orbit mixtape tracks).
If the form forces a single track, choose the agent-payments / AI-agents track.

## Team

Solo builder: Guo Guoguo (郭蝈蝈), Shanghai — short-video creator building
with an AI assistant. Team size: 1.
(If DoraHacks asks for team members, add only the account holder.)

## Links to fill in at submission

- GitHub repo: `https://github.com/<YOUR_GITHUB_USERNAME>/clipsplit-agent`  ← replace after push (see below)
- Demo video: `https://github.com/<YOUR_GITHUB_USERNAME>/clipsplit-agent/blob/main/demo.mp4`
  (60s, 1920×1080, in repo root; if DoraHacks wants a hosted video URL instead,
  upload the same demo.mp4 to YouTube/Bilibili unlisted and paste that link)
- Testnet tx (main): https://stellar.expert/explorer/testnet/tx/9040b6892a2df6481dbd625be764f8eec2cb2be3ed3f0dd7f0775feb8e86b90e
- Testnet tx (reproducibility re-run 2026-12-24): https://stellar.expert/explorer/testnet/tx/3b91eb318f98520f8d79a12921dfbbb8772e0dc5a0912475bca82d73a5e43c22

---

## Remaining steps — USER ACTION REQUIRED (not done by agent)

### 1. GitHub: authorize + push (about 2 minutes)

Why you: Muse's GitHub connection has not finished repository selection, so
the agent cannot create/push a repo under your account. One command does the rest:

```bash
cd ~/workspace/contests/stellar
./push-to-github.sh <your-github-username>
```

Before running, do ONE of: (a) `gh auth login` in a terminal, or
(b) on github.com create an empty PUBLIC repo named `clipsplit-agent`
(no README/license init). The script checks no secret keys/.env are tracked,
commits everything (including demo.mp4, 1.3 MB), creates the repo if `gh` is
authenticated, and pushes to `main`. Then open
`https://github.com/<your-github-username>/clipsplit-agent` and confirm
README + demo.mp4 + EVIDENCE.md are visible.

### 2. DoraHacks: register + submit (user account, before 2026-12-30 04:00 Beijing)

1. Open https://dorahacks.io/hackathon/stellar-hacks-full-orbit/detail
2. Sign up / log in (email or GitHub login — your own account; free, no card).
3. Click **Submit / BUIDL** (join the hackathon first if prompted).
4. Project name: `ClipSplit Agent`
5. Tagline / one-liner: paste the Tagline section above.
6. Description: paste the Description section above verbatim.
7. Track: agent payments (× creator economy if multi-select).
8. GitHub / repo link: paste the pushed repo URL from step 1.
9. Demo video link: paste the demo.mp4 GitHub link (or hosted upload link).
10. Tags/tech stack: paste the Tech stack line above. Team: solo (yourself).
11. Submit, then screenshot the confirmation page and keep the BUIDL URL.
12. If a field asks for a Stellar address/tx, paste the main testnet tx link above.
    Do NOT enter any secret key (S...) anywhere — none is needed.

### 3. If it wins (user only)

Payee completes Didit ID + selfie KYC and W-8BEN within 14 days; prize paid in XLM.
