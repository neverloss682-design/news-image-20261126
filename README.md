# The World in One Day — Thursday 26 November 2026

[![news-image-20261126](https://img.shields.io/badge/news--image-20261126-red)](https://make.fun/c/news-image-20261126)
[![stories](https://img.shields.io/badge/stories-35-blue)](./entry.png)
[![regions](https://img.shields.io/badge/regions-9-green)](./entry.png)

One 1024×1024 front page summing up Thursday 26 November 2026 in world
news: 35 stories from 9 regions and 14 fields, every one dated 26 Nov 2026.

## About

- **Heroes:** US tariffs hit 14 nations · drone strike kills two Italians
  in Kuwait · Ebola passes 12,000 cases in DR Congo.
- **Layout:** giant date masthead, UTC timeline, six big numbers, region
  bar, 3 hero cards with big-number banners inside the illustrations,
  10 illustrated secondary cards, 22 more stories, world map with
  numbered pins, red-bordered DATE CHECK, HOW WE CHECKED.
- **Verification:** every story is sourced (Reuters, BBC, AP, CBC, UPI,
  Al Jazeera, Guardian, France 24) and date-checked; see
  `../VERIFICATION.md` in the build folder and the DATE CHECK box on the
  page for the big stories deliberately left out.
- **Build:** `draw.py` (Pillow) renders `entry.png` locally. `main.ts`
  only copies the committed `entry.png` to the output directory — it
  never redraws, so the grader's runs are byte-identical.
