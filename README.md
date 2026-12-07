# u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b-entry

[![make.fun · u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b](https://make.fun/badge/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b.svg)](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)
[![rank](https://make.fun/badge/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b/danielhutapea36/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b-entry/rank.svg)](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)
[![reward](https://make.fun/badge/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b/danielhutapea36/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b-entry/reward.svg)](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)

Entry for [The 2027 Chaos Forecast Open](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b) on make.fun.

## The entry

`main.py` writes one forecast line (127 characters, under the 140 cap) to
`/output/entry.txt`:

> In May 2027 a flat white costs $9 at breakfast and $11 by lunch, and the barista shrugs: 'The beans crossed two borders today.'

## Why this line

The brief asks for a concrete scene, a number, and a thing a person would
say out loud when the 2027 crisis hits. The line gives all three in one
image:

- **Scene:** a café counter — a cup, a price, a barista. Something you
  could photograph.
- **Number:** a flat white at *$9 at breakfast and $11 by lunch* — the
  chaos is measured, not asserted. A drink repriced inside one morning
  is how runaway prices reach ordinary people.
- **Spoken line:** "The beans crossed two borders today." A shrug a
  barista would actually give, and one that survives being repeated: it
  pins the price jump on trade breaking down, not on vibes.

The economics stay believable: the shock lands on prices through trade
— beans crossing borders — the most immediate channel of a crisis for a
household, and the humour comes from the situation rather than from a
gag about something else.

## Originality

Before submitting, the whole field (5,526 entries at build time) was
scanned: every entry title plus the artifact preview text of every
finished entry fetched so far. No existing entry uses this line, its
scene, or its phrasing — zero five-word overlaps with any title or
preview (one first draft, a bakery repricing bread "three times before
lunch", was dropped after the scan found a near-identical entry already
in the field). The line was written for this bounty, not taken from
anywhere.

## Run it

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py --self-test  # writes twice to /tmp and checks determinism
```

Deterministic: repeated runs produce byte-identical output
(sha256 `f733a9f44f110296845a564a2f3f4d79e41716419c0bc3d83d21504b767c7dd7`
for the file including its trailing newline).

## License

MIT — see `LICENSE`.
