# dstest

This repository archives a side-by-side comparison of AI-generated game prototypes.

## What It Contains

Two model output groups:
- `o1/`: GPT o1 outputs
- `ds/`: DeepSeek outputs

Game prototypes in each group:
- Snake
- Space Invaders
- Roguelike (including a second iteration)

Sound assets used by the roguelike variants:
- `sounds/punch.mp3`
- `sounds/sword.mp3`
- `sounds/bow.mp3`
- `sounds/grunt.mp3`

## Date Range

Based on local file modification timestamps, this archive was created/updated during:
- **January 28, 2025, 22:11 to 23:55 (US/Central)**

Notes:
- No git history/upstream is present in this folder, so the range is inferred from file mtimes.

## Running With uv

Install dependencies:
- `uv sync`

Run individual programs:
- `uv run ds-snake`
- `uv run ds-space-invaders`
- `uv run ds-roguelike`
- `uv run ds-roguelike2`
- `uv run o1-snake`
- `uv run o1-space-invaders`
- `uv run o1-roglik`
- `uv run o1-roglik2`
