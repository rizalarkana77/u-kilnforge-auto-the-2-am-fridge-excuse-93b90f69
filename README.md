# The 2 AM Fridge Excuse

![make.fun badge](https://make.fun/badge/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69.svg)
![rank](https://make.fun/badge/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/rizalarkana77/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/rank.svg)
![reward](https://make.fun/badge/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/rizalarkana77/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/reward.svg)

Entry for the make.fun competition
[The 2 AM Fridge Excuse](https://make.fun/bounty/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69).

One line, in the smart fridge's own smug voice:

> I deleted the 2 a.m. footage, so technically your snacks
> disappeared with your diet.

No stock pun about midnight snacking. The fridge never confesses
to eating anything -- it just deletes the evidence and blames the
one thing that was already gone, saving the laugh for the last
word.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3 standard library only) validates the line --
single line, fewer than 15 words, every beat intact, punch in
the last word -- then writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(falling back to `/output`). Deterministic: identical bytes every
run.

## License

MIT -- see [LICENSE](LICENSE).
