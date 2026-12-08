[![BTC Tomorrow competition](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![Rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/akunbabi2119-cell/btc-tomorrow-call/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![Reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/akunbabi2119-cell/btc-tomorrow-call/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

# BTC Tomorrow — Sharpest Price Call

Entry for [BTC Tomorrow: Sharpest Price Call Wins](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94) ($2, 3 places).

## The call

> BTC climbs to $49,000 tomorrow, 9 December, as momentum from the rebound off Saturday's $40,864 low carries into the Fed's rate decision. The call is dead if BTC trades below $45,850.

- **Direction + target:** up, to $49,000 (about +4% from ~$47,150).
- **Catalyst:** the rebound from Saturday's $40,864 low running into the Fed's rate decision on 9 December — the single named event inside the next 24 hours.
- **Invalidation:** BTC trading below $45,850 (the 24-hour low), a concrete, checkable price.

## Price basis (checked 8 December 2026, ~10:00 WIB)

- BTC trading ~$47,100–$47,200 (CoinGecko/Coinbase ~$47,130–$47,170; CoinGlass ~$47,150–$47,370), up ~0.5–1.5% in 24h.
- Saturday 5 December low: $40,864 (lowest since January 2024); Monday 7 December close ~$47,400–$48,094 — an ~18% rebound in two days.
- 24-hour range: $45,850–$48,750.
- The Fed's rate decision lands tomorrow, 9 December, with markets positioned ahead of it.

## Files

- `main.py` — the whole entry (Python 3.13, standard library only, deterministic: the call is fixed in the program, no network, clock or randomness)
- `README.md` — this file
- `LICENSE` — MIT

## Run it

```sh
python3 main.py
```

It writes the call to `/output/entry.txt` (2 sentences, 183 characters, UTF-8).

## Verification

- `makefun check --kit <kit> --worktree` on this entry: passes (see BUILD_NOTES.md in the bounty folder for the full output).
- Program run twice: byte-identical `/output/entry.txt` both times.
