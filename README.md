# Toward a Quantum-Resistant Bitcoin Architecture

A systematization of quantum threats to Bitcoin, post-quantum signature options and migration paths, with a reproducible block-space model. **Version 2.10, December 14, 2026.**

📄 **[Read the full study (PDF)](paper/quantum-resistant-bitcoin-architecture-v2.10.pdf)** · 📘 **[Plain-language guide](guide/en.md)**

## Plain-language guide in 8 languages

A short guide for non-specialists explains what the study is about before you read it.

| Language | Guide | PDF |
| --- | --- | --- |
| English | [en.md](guide/en.md) | [en.pdf](guide/pdf/en.pdf) |
| 中文 (简体) | [zh.md](guide/zh.md) | [zh.pdf](guide/pdf/zh.pdf) |
| हिन्दी | [hi.md](guide/hi.md) | [hi.pdf](guide/pdf/hi.pdf) |
| Español | [es.md](guide/es.md) | [es.pdf](guide/pdf/es.pdf) |
| العربية | [ar.md](guide/ar.md) | [ar.pdf](guide/pdf/ar.pdf) |
| Français | [fr.md](guide/fr.md) | [fr.pdf](guide/pdf/fr.pdf) |
| বাংলা | [bn.md](guide/bn.md) | [bn.pdf](guide/pdf/bn.pdf) |
| Português | [pt.md](guide/pt.md) | [pt.pdf](guide/pdf/pt.pdf) |

The Chinese, Hindi, Spanish, Arabic, French and Bengali translations have not yet been reviewed by native speakers. Corrections are welcome through issues or pull requests.

## Main findings

- **The thesis in one line: P2MR to hide keys + SHRINCS to sign + early voluntary migration**, with a per-wallet hybrid as optional hardening. A one-page summary is on page 2 of the study. Both public designs of December 2026, the cryptography-upgrade design and Hashcover, share this core; they differ on the Tripwire.
- **Signatures are the weak point, not mining.** A cryptographically relevant quantum computer would break Bitcoin's ECDSA and Schnorr signatures; proof of work and hash functions would hold.
- **A larger curve does not help.** Moving from 256 to 384 bits raises the quantum requirement by only about 1.5× in logical qubits and 3.5× in gates.
- **Hiding keys and authorizing spends are separate jobs.** P2MR (BIP-360) reduces exposure at rest but adds no post-quantum signatures; on-spend attacks need a new signature scheme.
- **Block space is the cost.** Under a P2MR baseline, post-quantum spends weigh 1.9× to 14× as much as today's Taproot key-path spend.
- **Exposure is substantial and partly behavioral.** Available estimates put roughly 30% of supply behind already-revealed public keys, with address reuse a large share.
- **The case for acting now rests on migration time**, not on a prediction of when a capable machine will exist.

## Repository contents

| Path | Contents |
| --- | --- |
| `paper/` | The study, version 2.10, as PDF and DOCX (earlier versions kept for reference) |
| `guide/` | Plain-language guide in Markdown, one file per language |
| `guide/pdf/` | The same guide as PDF |
| `code/weight_model.py` | The weight model behind every block-space figure (Python 3, standard library only) |

## Reproducing the block-space figures

```bash
python3 code/weight_model.py
```

The output matches the chart and tables in section 6 and the appendix of the study.

## What changed in v2.10

- **Validation cost is now measured, not estimated** (section 6). Two independent benchmarks put SHRINCS stateful verification at 0.53x to 0.81x a Schnorr verification per signature and the stateless fallback at 3.17x to 4.5x, with per-byte costs 10.5x to 43.3x lower. Both conclude that block space binds before validation CPU does. Caveat carried into the text: a Schnorr verification costs between 127 and about 970 SHA-256 compressions depending on hardware SHA acceleration, so the advantage depends on the node having SHA-NI or the ARMv8 crypto extensions. Research item 2 moves from open to partly answered.
- **A concrete version of the December claims was tested, and failed** (section 2). The 2008 Debian OpenSSL weak-RNG theory was rebuilt and run against the 5.5 million public keys exposed on chain between 2009 and 2012. No key matched across more than thirteen million candidates. The theory also fails on dates: the earliest blocks predate any Linux release of Bitcoin.
- **A measured base rate for one-time-value reuse** (section 4). The same work found 126 reused ECDSA nonces across 12.8 million signatures and recovered 133 private keys, all from outputs emptied years earlier. That is a count of how often real wallets failed to keep a one-time value unique, which is the requirement SHRINCS's stateful counter reintroduces.
- Five sources added. No existing figure changes.

## What changed in v2.9

- Two public challenges are recorded, both of which bear on earlier sections.
- **CurveSmash** (section 2): an open challenge on the *unrestricted* secp256k1 discrete logarithm. Its leaderboard is easy to misread. Entries are scored as log2 of total work in units of 1,000 AArch64 instructions at a success probability of about 0.39, which is not comparable with the 2^128 group operations quoted for Pollard rho. Qualification baselines sat near 2^129 in that unit and the best listed entries near 2^126, all awaiting review, with submissions describing themselves as conservative accounting controls rather than practical attacks. Read correctly it is mild evidence *against* rapid classical erosion: open, AI-assisted effort on the full curve is landing beside the generic baseline, not far below it.
- **shrincspl.us** (section 6): the Blockstream and Yukon challenge opened December 3, 2026 has roughly halved the stateless hash-based signature, from the 5,777-byte fallback to reported leaderboard entries around 2,762 to 2,888 bytes. Re-running the appendix model at 2,762 bytes gives 850 vB for a stateless single-signature spend, 5.5x Taproot instead of 10.4x, and 1,562 vB for 2-of-3, 10.1x instead of 19.9x.
- The draft sizes remain the planning figures: the leading entries are days old, partly agent-found, with essentially no independent cryptanalysis, and Blockstream states the challenge does not change Bitcoin's rules or call for a rapid soft fork.
- Five sources added. No existing figure changes.

## What changed in v2.8

- Section 2 now carries a second threat line: the classical attacks on elliptic-curve cryptography reported in December 2026, marked as unconfirmed. No paper has been published, no curve has been named, and no attack on secp256k1 has been demonstrated.
- The classical cost figures are recomputed under the reported model. A 256-bit curve would hold about 2^85 rather than 2^128, and the gain from moving to a 521-bit curve falls from a factor of 2^132 to 2^88.
- Two places where the study argued from classical margin while section 2 recognised only Shor are corrected: the abstract's bullet on larger curves, and the cross-reference in section 5.
- What the web actually did: on December 11, 2026 Cloudflare began reissuing over a hundred million certificates, moving certificate-authority and leaf keys from P-256 to P-384, ahead of the P-256 distrust dates (Windows February 23, 2027; Chrome and Edge March 15, 2027).
- The destination is a larger classical curve, not a post-quantum one. Cloudflare states plainly that P-384 is not post-quantum and calls the move interim guidance while browsers cannot yet trust post-quantum certificates. The signature layer, the same layer Bitcoin must change, has no deployable post-quantum option.
- Under the reported N/3 model a 384-bit curve holds about 2^128, exactly the margin a 256-bit curve was believed to hold. Treating P-384 as a remedy implies a weakness that scales with field size rather than one specific to a curve's shape, and such a weakness would not spare secp256k1 on account of its Koblitz form. That inference is this study's, not the sources'.
- Six sources added. No existing figure changes.

## What changed in v2.7

- Correction: BIP-360 is now v0.13.0, which executes depth-zero scripts normally. The model's comment said they were anyone-can-spend, which was only true of v0.12.
- SHRINCS: independent implementations and a Lean formalization, simulated cost of reusing a counter (fee bumps are the likeliest trigger), on-chain privacy of stateful signatures, and the size of a verifier written without a new opcode.
- The Finney-512 curve candidate (bitcoin/bips #2416) and the first wallet-layer draft for post-quantum keys (bitcoin/bips #2409).
- No figure changes.

## What changed in v2.6

- Revised verdict on P-521: not a quantum defence, but an optional bridge that keeps xpubs, multisignatures and existing protocols with a wider classical margin while SHRINCS cannot provide them. A standard curve is also better supported than a new Bitcoin-only curve.
- Note on P-521's provenance (coefficient from an unexplained seed; low practical risk) and on secp256k1's curve shape.
- Side-by-side table of the two designs' spending paths, and two points it shows: separating paths by leaf version makes a later switch-off of elliptic-curve paths clean, and a hidden elliptic-curve script becomes exposed once the wallet descriptor leaks.
- No figure changes.

## What changed in v2.5

- Comparison with Hashcover, the minimal proposal (P2MR and SHRINCS only, no P-521, no Tripwire).
- The study's verdict on the one point the two December 2026 designs disagree on: ship the expectation of disabling elliptic-curve paths together with P2MR, because added later it would seize coins from trees without a SHRINCS leaf. Leave P-521 for a separate decision.
- No figure changes.

## What changed in v2.4

- Corrects how the Tripwire is described: it is a pre-commitment that lets a future community disable elliptic-curve paths in the new output type without confiscating coins, not a warning system.
- Adds what the design does not cover (legacy outputs, wallets that lose their SHRINCS key) and an option for migrated coins in the governance section.
- Two new sources, including the public SHRINCS review at shrincs.review. No figure changes.

## What changed in v2.3

- One-page thesis summary after the abstract.
- Comparison with the December 2026 cryptography-upgrade design posted on Delving Bitcoin (P2MR leaf versions, SHRINCS, P-521 leaves, Tripwire).
- One new risk, one new research item (exact security of SHRINCS's stateless fallback) and three new sources. No figure or recommendation from v2.2 changed.

## Scope and limitations

This is a systematization of published work, not new cryptanalysis. It runs no experiments or benchmarks of its own, makes no prediction of when a capable quantum computer will exist, and is not investment advice. The proposals it discusses are drafts and research; none has an activation date. Every key claim is tied to its source in the references table of the study.

## How to cite

See [`CITATION.cff`](CITATION.cff), or:

> ElChefZ (2026). *Toward a Quantum-Resistant Bitcoin Architecture*, version 2.10. https://github.com/ElChefZ/quantum-resistant-bitcoin

## Contributing

Issues and pull requests are welcome, especially corrections backed by a source and reviews of the translations by native speakers.

## License

Text, figures and documents are licensed under [CC BY 4.0](LICENSE-CC-BY-4.0). Code is licensed under the [MIT License](LICENSE).
