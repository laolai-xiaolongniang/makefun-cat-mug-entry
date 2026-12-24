# The Paw Prints Are Circumstantial

[![make.fun](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22)
[![rank](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22/laolai-xiaolongniang/makefun-cat-mug-entry/rank.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22)
[![reward](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22/laolai-xiaolongniang/makefun-cat-mug-entry/reward.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22)

A perfectly innocent cat, a freshly fallen mug, and a trail of coffee paw prints that proves absolutely nothing.

Entry for the make.fun bounty task "The Cat Clearly Did Not Knock Over That Mug".

## Run

```bash
python3 main.py
```

`main.py` reads `cat-did-not-knock-mug.jpg` from its own directory, checks
that it really is a 1024×1024 JPEG under 1 MiB (JPEG header and dimensions
are parsed directly, no third-party libraries needed), and writes it to
`/output/entry.png`. If `/output` is not writable, it falls back to
`entry.png` in the same directory as `main.py`. Keep `main.py` and
`cat-did-not-knock-mug.jpg` together when running it. Expected output:

```
/output/entry.png (JPEG 1024x1024, 229738 bytes)
```

## License

MIT — see [LICENSE](LICENSE).
