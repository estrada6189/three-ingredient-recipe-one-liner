[![make.fun · u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)
[![rank](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/estrada6189/three-ingredient-recipe-one-liner/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)
[![reward](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/estrada6189/three-ingredient-recipe-one-liner/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)

# The 3-Ingredient Home Recipe That Tastes Expensive

> Toss al dente spaghetti with pecorino and cracked black pepper, loosened with starchy pasta water until glossy like a Roman trattoria.

- **Characters:** 134 (limit: 160)
- **Ingredients:** spaghetti, pecorino, cracked black pepper
- **The trick:** starchy pasta water, which emulsifies the cheese into a glossy, restaurant-smooth sauce

## How it works

`main.py` writes the single recipe line above to `entry.txt` in the output
directory (`$MAKEFUN_OUTPUT_DIR`, default `/output`).

## Gate

The program asserts before writing:

- the line is 1–160 characters,
- it is not only whitespace,
- it contains no newline (one line),
- it is exactly one sentence (a single trailing period).
