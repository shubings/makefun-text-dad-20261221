# Ok. Ask Your Mother. — Text From Dad

![make.fun](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175.svg)
![rank](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175/shubings/makefun-text-dad-20261221/rank.svg)
![reward](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175/shubings/makefun-text-dad-20261221/reward.svg)

Competition: [the bounty page](https://make.fun/bounty/u-ikancesi-text-from-dad-3289d175)

A deterministic, standard-library-only Python entry that writes one
line (at most 160 characters) to `entry.txt`: a dad's reply in three
moves — "Ok," delegation to Mom, and tire advice diagnosed from a
photo sent last Christmas.

## Run

```sh
python3 main.py
```

Writes the entry line to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that
variable is set, else `/output/entry.txt` when `/output` exists, else
`./entry.txt`. No dependencies, no network, no randomness.
