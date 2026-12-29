# Testnet Evidence — ClipSplit Agent

All transactions below were executed on **Stellar testnet** on 2026-12-24 with
free Friendbot XLM (no real funds) and independently re-verified via the
Horizon API (`successful: true`, operation list and balances checked).

## 1. CLI demo — 120 XLM split 50/30/20 (main evidence)

- Instruction: `split 120 XLM for video day4-fitness: creator 50%, editor 30%, camera 20%`
- **Tx hash:** `9040b6892a2df6481dbd625be764f8eec2cb2be3ed3f0dd7f0775feb8e86b90e`
- Explorer: https://stellar.expert/explorer/testnet/tx/9040b6892a2df6481dbd625be764f8eec2cb2be3ed3f0dd7f0775feb8e86b90e
- Horizon: https://horizon-testnet.stellar.org/transactions/9040b6892a2df6481dbd625be764f8eec2cb2be3ed3f0dd7f0775feb8e86b90e
- Ledger: 6411298 · Memo: `clipsplit:day4-fitness` · Operations: 3 · Created: 2026-12-24T02:42:29Z
- Agent wallet: `GBPW2B27VZUIX6TG76WXP2EKMSWB4A6XDKEGV5KIBRVAMI44KMEI3RPO` (Friendbot-funded 10,000 XLM → 9,879.99997 after split + fee)

| Role | Wallet | Payout | Verified balance |
|---|---|---|---|
| creator (50%) | `GBFJXI3DIOTC7COO53MHX4UHP56PY2IXTNAIGBSF52UHRQKVJ6U5ZITF` | 60 XLM | 60.0000000 ✅ |
| editor (30%) | `GCW7AZCJAJKWH5SHJS6PSWWZACEB2KQDFWB37CIBIILUPII54YIXPGIU` | 36 XLM | 36.0000000 ✅ |
| camera (20%) | `GCHVAIUJRAXH37KH57ZLZLPKUBINO2CFVYIL2IQKU6GTIBE4XUF2RCXO` | 24 XLM | 24.0000000 ✅ |

All three payees were brand-new accounts, created and paid in the same atomic
transaction (`create_account` × 3).

## 2. Web UI demo — 50 XLM split 70/30

- Instruction: `split 50 XLM for video ui-demo: creator 70%, editor 30%` (via `app.py` `/api/execute`)
- **Tx hash:** `a03e0dcdb0103c37f6e281c90190d9251c8a621b82fa1af4d8827d826ac470ce`
- Explorer: https://stellar.expert/explorer/testnet/tx/a03e0dcdb0103c37f6e281c90190d9251c8a621b82fa1af4d8827d826ac470ce
- Ledger: 6411304 · Memo: `clipsplit:ui-demo` · Operations: 2 · Created: 2026-12-24T02:42:59Z
- Payouts: creator `GBRQUPLHQ4ESOTS5DXUN3JMZJJT42AZGD7VX5Z7EZNAAC54FENLAO4A4` 35 XLM; editor `GD4WGFZL36X4IMXLQBEPOKS67JQWOLQJIFHBDRCKLQPXI5LLGMGZDPY2` 15 XLM

## 3. First CLI run (repeatability)

- **Tx hash:** `e80e05efb5f91ceb468385e8808fcd8755869bf419bb9e344e77e4f2421dfae5`
- Explorer: https://stellar.expert/explorer/testnet/tx/e80e05efb5f91ceb468385e8808fcd8755869bf419bb9e344e77e4f2421dfae5
- Ledger: 6411292 · Operations: 3 (60/36/24 XLM) · Created: 2026-12-24T02:41:59Z

## 4. Reproducibility re-run (2026-12-24, closing verification)

- Full test suite: `9 tests, OK` (offline).
- Fresh `demo.py` run succeeded end-to-end in ~11s:
  - **Tx hash:** `3b91eb318f98520f8d79a12921dfbbb8772e0dc5a0912475bca82d73a5e43c22`
  - Explorer: https://stellar.expert/explorer/testnet/tx/3b91eb318f98520f8d79a12921dfbbb8772e0dc5a0912475bca82d73a5e43c22
  - Ledger: 6411797 · Operations: 3 (60/36/24 XLM) · Balances verified OK on Horizon
  - Agent balance after: 9879.9999700 XLM (10,000 Friendbot − 120 split − fee)

## Reproduce

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python demo.py        # fresh wallets + new testnet tx, ~30s
.venv/bin/python -m unittest discover -s tests -v   # 9 offline tests
```
