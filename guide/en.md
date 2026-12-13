# Bitcoin and Quantum Computers: A Plain-Language Guide

December 13, 2026 · ElChefZ

*This guide explains, without technical background, what the study "Toward a Quantum-Resistant Bitcoin Architecture" (version 2.8) is about. It is a starting point, not a replacement for the full text.*

## The short version

- **The threat is real but not here yet.** A large enough quantum computer could forge the digital signatures that protect bitcoin. No machine today comes close, and the study makes no prediction of when one will.
- **A second, unconfirmed threat appeared in December 2026.** Reports described an attack on the same kind of cryptography that would need no quantum computer at all. No paper has been published and no attack on Bitcoin's curve has been demonstrated, but the companies that run the web's certificate system began replacing their keys within days.
- **Mining is not the weak point.** Bitcoin's mining and its hash functions would hold up; the signatures that prove who owns the coins would not.
- **Not all coins are equally exposed.** Coins become easier to attack once their owner's public key has appeared on the blockchain. Estimates put roughly 30% of all bitcoin in that position today, much of it because of reused addresses.
- **There is a path, and it costs block space.** The study proposes hiding keys, adding new signatures that quantum computers cannot break, and planning a migration. The new signatures are larger, so each block would fit fewer transactions.
- **The reason to start now is time, not panic.** Past Bitcoin upgrades took years to design and activate, and a migration of this size would likely take longer.

## What the problem is

Every bitcoin wallet has two related numbers. The **private key** is secret and works like the only key to a padlock. The **public key** is derived from it and works like the padlock itself: anyone can see it and check that a transaction was really "unlocked" by its owner. That check is a **digital signature**.

With ordinary computers, going backwards from the padlock to the key is practically impossible; it would take far longer than the age of the universe. A sufficiently powerful **quantum computer**, running a method known as Shor's algorithm, could do it. Whoever recovers a private key can move the coins it protects.

Other parts of Bitcoin are much less affected. Mining and the hash functions that link blocks together are only weakened modestly by quantum computers, and the study does not consider them the urgent problem. The weak point is the signatures.

## How close quantum computers are

Quantum computers are measured in **qubits**. Today's qubits make frequent errors, so many physical qubits are grouped to form one reliable **logical qubit**.

| | What it takes | Where things stood in 2026 |
| --- | --- | --- |
| Logical qubits | Fewer than 1,450 to break one Bitcoin key | About 70 in the largest public demonstrations |
| Physical qubits | Fewer than 500,000 | No machine at this scale with the required error rate |
| Time to break one key | Minutes, once such a machine exists | Not possible today |

The requirement comes from a 2026 estimate by Google researchers and coauthors. Its exact circuit was not published; the authors backed it with a cryptographic proof instead. Requirements have fallen sharply over the past decade as methods improved, and hardware keeps advancing, but the gap is still large. The study deliberately does not guess when it will close.

## A second kind of threat

In early December 2026 several reports described a weakness in elliptic-curve cryptography, the mathematics Bitcoin signatures rely on, that would need no quantum computer. The reported cost was hundreds of millions to billions of dollars, which would put it within reach of a state and out of reach of ordinary attackers. No paper has been published, no curve has been named, and no attack on Bitcoin's curve has been shown. The study records this as reported, not established.

What happened next is itself informative. The companies behind the web's certificate system did not wait. Cloudflare began replacing the keys in more than a hundred million certificates, and browsers and Windows set dates in early 2027 to stop trusting the old ones. The replacement is a larger ordinary curve, not a quantum-safe one, because quantum-safe signatures cannot yet be used in that system. Bitcoin faces the same trade-off.

## Is my bitcoin at risk?

It depends on whether your public key is already visible. Most addresses show only a fingerprint (a hash) of the key, and the key itself appears on the blockchain only when you spend from that address. That creates two situations:

- **Key already visible ("at rest").** The oldest address format, coins sitting on addresses that were spent from before (address reuse), and Taproot addresses (starting with bc1p) all show the key. An attacker with a quantum computer could work on these at leisure.
- **Key revealed when spending ("on spend").** When you send a transaction, your key becomes public for the few minutes before it is confirmed in a block. A future machine fast enough could try to forge a competing transaction in that window. Hiding keys does not solve this; only new signatures do.

Available estimates suggest that roughly **30% of all bitcoin** sits behind already-visible keys. Different studies count differently: some include only the oldest format (about 1.6 million BTC), others include reused addresses (around 6 million BTC). Reuse alone accounts for a large share, and that part can be reduced by better habits, with no change to Bitcoin itself.

**What you can do today:** there is no need to panic. Use a wallet that gives you a fresh address for every payment you receive, avoid sending coins back to an address you have already spent from, and keep your wallet software up to date. When the network adopts quantum-resistant addresses, moving coins to them will be the main protection.

## What the study proposes

**Why not just make the lock bigger?** It is the obvious idea, and the study checks it first. Against a quantum computer it fails: moving Bitcoin to a curve of 384 bits instead of 256 would raise the requirement by only about 1.5 times in qubits, a small step rather than a wall. A bigger curve is still worth something, for a different reason. It keeps features that the new quantum-safe signatures give up, and it widens the margin against the classical attacks reported in December 2026. The study treats it as an optional bridge during the transition, never as the answer.

Instead, the study separates three jobs that need different tools:

| Job | What it means in practice | Status |
| --- | --- | --- |
| 1. Hide keys | A new address type (proposal BIP-360, "P2MR") that keeps the public key out of sight until a coin is spent | Proposed, not activated |
| 2. Sign in a quantum-safe way | New kinds of signatures that quantum computers cannot forge. The study favors **hash-based signatures**, built on the same simple building blocks Bitcoin already trusts | Proposals under research |
| 3. Plan the transition | Wallets can require both the old and the new signature during the transition, keep backup spending paths, and the community must decide what happens to coins that are never moved | Open community decision |

The third job includes the hardest question: what to do with coins whose owners never upgrade, including early coins that may be lost. Options range from doing nothing, to limiting how fast such coins can be spent, to freezing them after a long deadline with a way for real owners to prove ownership. The study lays out these options and their trade-offs; it does not decide for the community.

**Others are moving the same way.** In December 2026, a group of Bitcoin Core contributors published a design for discussion that follows the same line: hidden keys, with hash-based signatures (SHRINCS) as the protection against quantum computers. It is still a discussion, not finished code.

## The trade-off: block space

Quantum-safe signatures are much larger than today's. A Bitcoin block has a fixed size limit, so larger transactions mean fewer of them per block and, when demand is high, higher fees.

| Kind of spend | Size compared with today | Simple transactions per block |
| --- | --- | --- |
| Today (Taproot) | 1× | about 6,500 |
| Most compact quantum-safe option studied | about 1.9× | about 3,400 |
| Hash-based option favored by the study | about 6× | about 1,100 |
| Largest standardized hash-based option | about 14× | about 470 |

The most compact option requires wallets to keep careful track of how many times each key was used; a mistake, such as restoring an old backup, could let an attacker forge signatures. The study treats that as a risk to be tested before wide use.

## Why start now

Bitcoin changes slowly by design: rule changes need broad agreement among developers, node operators, miners and users. The two most recent major upgrades show the pace. For Taproot, about 13 months passed between the final code and activation in November 2021, after years of earlier design work, and people kept adopting the new address type for years afterwards. A quantum upgrade adds two steps neither predecessor had: choosing a new signature scheme, and moving millions of existing coins. One co-author of the BIP-360 proposal has estimated about seven years for the full upgrade.

Keys that are already visible stay visible. If the work begins only once a capable machine is announced, those coins would be exposed for the entire migration.

## What the study does not claim

- It does not predict when a capable quantum computer will exist.
- It is not investment advice and does not say whether to buy, hold or sell.
- The proposals it discusses are drafts and research, not activated rules, and none has an activation date.
- It did not run its own experiments or benchmarks; its figures come from cited sources and a small, reproducible model included in the appendix.
- It does not treat the classical attack reported in December 2026 as established; it treats it as a possibility that would shorten the timeline without changing which signatures survive.

## Glossary

| Term | Plain meaning |
| --- | --- |
| Private key | The secret that lets you spend your coins |
| Public key | Derived from the private key; lets others verify your signatures |
| Digital signature | Proof, attached to a transaction, that the owner approved it |
| Hash | A short fingerprint of data; easy to compute, practically impossible to reverse |
| Address reuse | Receiving to an address you have already spent from, which leaves its key visible |
| Qubit / logical qubit | The basic unit of a quantum computer / an error-corrected group of physical qubits |
| Soft fork | A backward-compatible change to Bitcoin's rules, adopted by the network |
| BIP | Bitcoin Improvement Proposal, the format for proposing changes |
| Block space | The limited room in each block; bigger transactions use more of it |

## How to read the full study

The full study is technical, but its structure follows this guide:

| If you want to know | Read |
| --- | --- |
| A one-page summary of the thesis | Page 2, "Thesis at a glance" |
| How the study grades evidence and key terms | Section 1 |
| What a quantum computer would need, the reported classical attacks, and what a bigger curve is actually good for | Section 2 |
| How many coins are exposed and why estimates differ | Section 3 |
| Which quantum-safe signatures exist and their trade-offs | Section 4 |
| The proposed design | Section 5 |
| The cost in block space | Section 6 |
| Timelines and options for coins that never move | Section 7 |
| Risks, open questions and the research still needed | Section 8 |
| What changed between versions | Section 9 |

Every key claim in the study is linked to its source in the references table at the end.
