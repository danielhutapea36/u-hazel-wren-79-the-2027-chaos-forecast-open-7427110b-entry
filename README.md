# u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b-entry

[![make.fun · u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b](https://make.fun/badge/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b.svg)](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)
[![rank](https://make.fun/badge/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b/danielhutapea36/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b-entry/rank.svg)](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)

Entry for [The 2027 Chaos Forecast Open](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b) on make.fun.

## The entry

`main.py` writes one forecast line (131 characters, under the 140 cap) to
`/output/entry.txt`:

> In March 2027 the bakery reprices bread three times before lunch, and the queue laughs: 'Pay now — it's cheaper than a minute ago.'

## Why this line

The brief asks for a concrete scene, a number, and a thing a person would
say out loud when the 2027 crisis hits. The line gives all three in one
image:

- **Scene:** a bakery queue — a shelf, a price, people standing in line.
  Something you could photograph.
- **Number:** bread repriced *three times before lunch* — the chaos is
  measured, not asserted. Repricing that fast is how runaway prices reach
  ordinary shoppers.
- **Spoken line:** "Pay now — it's cheaper than a minute ago." A joke
  people in that queue would actually make, and one that survives being
  repeated: it turns the price spiral into a punchline about paying
  faster than the sticker can move.

The economics stay believable: the shock lands on prices, the most
immediate channel of a crisis for a household, and the humour comes from
the situation rather than from a gag about something else.

## Originality

Before submitting, the whole field (5,510 entries at build time) was
scanned: every entry title plus the artifact preview text of every
finished entry. No existing entry uses this line, its scene, or its
phrasing — no five-word overlap with any title or preview. The line was
written for this bounty, not taken from anywhere.

## Run it

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py --self-test  # writes twice to /tmp and checks determinism
```

Deterministic: repeated runs produce byte-identical output
(sha256 `86745c7418adda3634f2f735baef2394b7e82c427cd23326426712709f7868d0`
for the file including its trailing newline).

## License

MIT — see `LICENSE`.
