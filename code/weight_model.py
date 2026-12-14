# Simplified weight model for a 1-input, 2-output spend (v2.10, audited).
# Non-witness: version 4 + input count 1 + input 41 + output count 1
#   + 2 outputs x 43 (34-byte P2TR/P2MR scriptPubKey) + locktime 4
#   = 137 bytes = 548 WU.
# Witness: marker+flag 2, item count, each item with a CompactSize prefix.
# P2MR script-path spend: control block = 1 + 32*depth; the model uses depth 1
#   (BIP-360 v0.13.0 executes depth-0 scripts normally).
NONWIT = 137 * 4
LIMIT = 4_000_000
MAX_ELEM = 520  # BIP-342 push / element limit

def cs(n):    # CompactSize length prefix
    return 1 if n < 253 else 3 if n <= 0xFFFF else 5

def push(n):  # script push overhead
    return 1 if n <= 75 else 2 if n <= 255 else 3

def witness(items):
    return 2 + cs(len(items)) + sum(cs(x) + x for x in items)

def p2tr_keypath(sig=64):
    return NONWIT + witness([sig])

def p2mr(sig, pk, depth=1):
    if pk <= MAX_ELEM:  # leaf: <push pk> <SIGCHECK>
        return NONWIT + witness([sig, push(pk) + pk + 1, 1 + 32 * depth])
    # leaf: <push32 H(pk)> <SIGCHECK_HASHED>; full key as a witness item
    return NONWIT + witness([sig, pk, 1 + 32 + 1, 1 + 32 * depth])

def p2mr_hybrid(sig, pk, depth=1):
    # leaf: <push pk> <PQ_CHECKSIGVERIFY> <push32 pk_schnorr> OP_CHECKSIG
    return NONWIT + witness([64, sig, push(pk) + pk + 1 + 33 + 1,
                             1 + 32 * depth])

def p2mr_2of3(sig, pk):  # three 2-of-2 leaves, depth 2
    if pk <= MAX_ELEM:
        return NONWIT + witness([sig, sig, 2 * (push(pk) + pk) + 2, 65])
    return NONWIT + witness([sig, pk, sig, pk, 2 * 33 + 2, 65])

rows = [
    ('Schnorr, P2TR key path (today)', p2tr_keypath()),
    ('Schnorr, P2MR script path', p2mr(64, 32)),
    ('SHRINCS stateful, smallest', p2mr(548, 48)),
    ('FN-DSA-512 (key in witness)', p2mr(666, 897)),
    ('Bounded hash-based, 2^20', p2mr(3128, 32)),
    ('ML-DSA-44 (key in witness)', p2mr(2420, 1312)),
    ('Bounded hash-based, 2^40', p2mr(4036, 32)),
    ('SHRINCS stateless fallback', p2mr(5777, 48)),
    ('SLH-DSA-SHA2-128s', p2mr(7856, 32)),
]
base = rows[0][1]
for name, w in rows:
    print(f'{name:32s} {w:6d} WU {LIMIT // w:6d} tx/block  x{w / base:.2f}')
print('hybrid AND overhead:', p2mr_hybrid(3128, 32) - p2mr(3128, 32), 'WU')
for name, s, k in [('Schnorr P2MR', 64, 32), ('FN-DSA-512', 666, 897),
                   ('Bounded hash 2^20', 3128, 32), ('ML-DSA-44', 2420, 1312)]:
    w = p2mr_2of3(s, k)
    print(f'2-of-3 {name:20s} {w:6d} WU {LIMIT // w:5d} tx/block')
