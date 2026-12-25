# One-Line Recipe for the Perfect Bowl of Ramen

[![make.fun competition](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636.svg)](https://make.fun/c/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)
[![rank](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/sw897636-web/ramen-one-line-20261225/rank.svg)](https://make.fun/c/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)
[![reward](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/sw897636-web/ramen-one-line-20261225/reward.svg)](https://make.fun/c/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)

An entry for the make.fun bounty [One-Line Recipe for the Perfect Bowl of Ramen](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636): a complete ramen recipe in one sentence of at most 200 characters — broth, noodles and timing, tare, toppings, and one memorable trick.

The trick is the tare itself: an egg yolk whisked with shoyu and sesame oil in the bowl, so the hot broth ladled over it turns silky as it lands.

> Whisk egg yolk with 2 tbsp shoyu and 1 tsp sesame oil in the bowl, ladle in ginger-chicken broth simmered 15 min until silky, add thin noodles boiled 90 seconds, top with chashu, scallions and nori.

## How it works

`main.py` is a dependency-free Python 3 program. It checks that the entry is a single non-blank sentence of 1–200 characters, then writes it (with a trailing newline) to `entry.txt` inside the directory named by the `MAKEFUN_OUTPUT_DIR` environment variable, falling back to `/output` when that variable is not set. The `entry.txt` in this repository is a static copy of the same line.

## Run it locally

```bash
MAKEFUN_OUTPUT_DIR=/tmp/ramen-out python3 main.py
cat /tmp/ramen-out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
