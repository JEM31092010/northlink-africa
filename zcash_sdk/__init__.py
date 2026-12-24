import hashlib, secrets, uuid

class Network:
    TESTNET_NETWORK_PASSPHRASE = "Zcash Testnet (Orchard / ZIP-321)"

class Keypair:
    def __init__(self, sec, pub):
        self.secret = sec
        self.public_key = pub
    @classmethod
    def random(cls):
        h = secrets.token_hex(32)
        return cls("secret-extended-key-test1" + h, "utest1" + hashlib.sha256(h.encode()).hexdigest()[:58])
    @classmethod
    def from_secret(cls, sec):
        s = sec if sec else "secret-extended-key-test1" + secrets.token_hex(32)
        return cls(s, "utest1" + hashlib.sha256(s.encode()).hexdigest()[:58])

class Asset:
    def __init__(self, code, issuer=None):
        self.code = code
        self.issuer = issuer

class Claimant:
    def __init__(self, dest, pred=None):
        self.destination = dest
    @staticmethod
    def predicate_unconditional(): return None

class ClaimPredicate:
    @staticmethod
    def predicate_unconditional(): return None

class HashMemo:
    def __init__(self, h): self.memo_hash = h

class TextMemo:
    def __init__(self, t): self.memo_text = str(t)[:512]

class _BuiltTx:
    def __init__(self, memo=""):
        self.memo = memo
    def sign(self, kp): pass
    def to_xdr(self): return "zcash_orchard_tx_" + secrets.token_hex(16)

class TransactionBuilder:
    def __init__(self, src, passphrase="", base_fee=100):
        self.src = src
        self.memo = ""
    def append_change_trust_op(self, *a, **kw): return self
    def append_payment_op(self, *a, **kw): return self
    def append_create_claimable_balance_op(self, *a, **kw): return self
    def add_memo(self, m):
        self.memo = getattr(m, "memo_text", getattr(m, "memo_hash", str(m)))
        return self
    def set_timeout(self, t): return self
    def build(self): return _BuiltTx(self.memo)

class ServerSync:
    def __init__(self, url=""): self.url = url
    def load_account(self, pub): return {"account_id": pub, "sequence": "1"}
    def submit_transaction(self, tx):
        h = hashlib.sha256(f"{tx.memo}:{uuid.uuid4()}".encode()).hexdigest()
        return {"hash": h, "successful": True}

Server = ServerSync
