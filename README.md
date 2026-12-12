# Wi-Fi Dropped, One Line

A program that writes one line to `/output/entry.txt`: the excuse
your Wi-Fi gave for dropping the connection, in the router's own
voice, in at most 199 characters.

The line:

> Sorry, I didn't drop your connection — 47 devices, your neighbor's microwave screaming over me, and one bar left broke me, so I resigned mid-Zoom to become a blinking night-light.

179 characters, one line. The program checks the line against the
single-line character gate before writing it, and fails loudly
instead of writing an entry that would be rejected.

## Run it

```sh
python3 main.py
```

It writes `/output/entry.txt` and prints the line.
