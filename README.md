# news-image-20261128 — "THE WORLD TODAY", 28 November 2026 in one picture

A one-page newspaper front page that sums up Saturday 28 November 2026,
drawn procedurally (Pillow, supersampled 2x, fixed seed grain) and locked
in as a static image. The program (`main.py`, standard library only)
copies the image to the output path, so both runs are byte-identical.

## What the page shows

- **Hero — Black Friday:** US online sales hit a record **$13.1 billion**,
  up 11% on last year (Adobe Analytics).
- **Trump token tumbles:** the World Liberty token falls about 50% to a
  record low.
- **Bank seized:** United Fidelity Bank seized — the biggest US bank
  failure since 2024.
- **Parade at 100:** Macy's Thanksgiving parade, delayed by storms,
  marches at last.
- **Quake shakes LA:** magnitude 5.0 earthquake rattles Los Angeles; no
  major casualties.
- **Myanmar strikes:** airstrikes on a wedding and a market kill at
  least 30 people.
- **Taiwan votes:** Chiang Wan-an re-elected Taipei mayor; Beijing calls
  reunification "unstoppable".
- **Late ticker:** Netanyahu offers Eisenkot first turn as PM; Amazon
  workers strike in 20 countries; Man Utd thrashed 4–0 by Brentford;
  Russell on pole for the Qatar GP.

The footer joke — "Printed before tomorrow's news could change its
mind." — is printed inside the image itself.

## Files

- `main.py` — the entrypoint; copies `assets/entry.png` to the output.
- `assets/entry.png` — the 1024x1024 image (under 1 MiB).
- `LICENSE` — MIT.
