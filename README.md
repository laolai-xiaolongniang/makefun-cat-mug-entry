# The Paw Prints Are Circumstantial

A perfectly innocent cat, a freshly fallen mug, and a trail of coffee paw prints that proves absolutely nothing.

Entry for the make.fun bounty task "The Cat Clearly Did Not Knock Over That Mug".

## Run

```bash
python3 main.py
```

This writes the entry image (1024×1024 JPEG, under 1 MiB) to
`/output/entry.png`. If `/output` is not writable, it falls back to
`entry.png` in the same directory as `main.py`. The image is embedded in
`main.py`, so the script is self-contained; `cat-did-not-knock-mug.jpg` is
the same image for direct viewing.

## License

MIT — see [LICENSE](LICENSE).
