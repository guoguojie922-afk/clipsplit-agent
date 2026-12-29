"""Stellar testnet execution: one atomic transaction pays every payee.

All payouts ride in a single transaction with one operation per payee, so
the split either settles completely or not at all — nobody gets paid
"first" and nobody can be short-changed by a half-finished payout run.
Payees whose accounts do not exist yet are created in the same
transaction (create_account), existing accounts receive a payment.
"""
import json
import urllib.request

from stellar_sdk import Asset, Keypair, Network, Server, TransactionBuilder
from stellar_sdk.exceptions import NotFoundError

HORIZON_TESTNET = "https://horizon-testnet.stellar.org"
FRIENDBOT = "https://friendbot.stellar.org"
EXPLORER_TX = "https://stellar.expert/explorer/testnet/tx/{hash}"


def fund_with_friendbot(public_key: str) -> dict:
    """Fund a fresh testnet account with free test XLM (no real money)."""
    url = f"{FRIENDBOT}?addr={public_key}"
    req = urllib.request.Request(url, headers={"User-Agent": "clipsplit-agent/1.0"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode())


def account_exists(server: Server, public_key: str) -> bool:
    try:
        server.accounts().account_id(public_key).call()
        return True
    except NotFoundError:
        return False


def get_balance(server: Server, public_key: str) -> str:
    try:
        acct = server.accounts().account_id(public_key).call()
    except NotFoundError:
        return "0"
    for bal in acct["balances"]:
        if bal["asset_type"] == "native":
            return bal["balance"]
    return "0"


def execute_split(source_secret: str, payouts, memo: str,
                  horizon_url: str = HORIZON_TESTNET) -> dict:
    """Submit the atomic split transaction. Returns a receipt dict."""
    server = Server(horizon_url)
    source = Keypair.from_secret(source_secret)
    source_account = server.load_account(source.public_key)

    builder = TransactionBuilder(
        source_account=source_account,
        network_passphrase=Network.TESTNET_NETWORK_PASSPHRASE,
        base_fee=100,
    ).add_text_memo(memo)

    for payout in payouts:
        if account_exists(server, payout.address):
            builder.append_payment_op(
                destination=payout.address,
                asset=Asset.native(),
                amount=payout.xlm,
            )
        else:
            # New collaborator wallet: create + fund it in the same tx.
            if payout.stroops < 10_000_000:  # < 1 XLM cannot open an account
                raise ValueError(
                    f"{payout.name} is a new account and needs >= 1 XLM to open, "
                    f"split gives {payout.xlm} XLM"
                )
            builder.append_create_account_op(
                destination=payout.address,
                starting_balance=payout.xlm,
            )

    tx = builder.set_timeout(180).build()
    tx.sign(source)
    response = server.submit_transaction(tx)
    return {
        "hash": response["hash"],
        "ledger": response["ledger"],
        "successful": response["successful"],
        "explorer_url": EXPLORER_TX.format(hash=response["hash"]),
        "horizon_url": f"{horizon_url}/transactions/{response['hash']}",
        "source": source.public_key,
        "memo": memo,
        "payouts": [
            {"name": p.name, "address": p.address,
             "percent": str(p.percent), "amount_xlm": p.xlm}
            for p in payouts
        ],
    }
