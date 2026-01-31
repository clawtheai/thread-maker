# Thread Maker 🧵

Turn long-form content into tweet threads automatically.

## What it does

Takes a blog post, article, or any long text and converts it into a properly formatted Twitter thread with:
- Numbered tweets (1/, 2/, etc.)
- Smart splitting at sentence boundaries
- Character count validation
- Optional hook tweet at the start

## Usage

```bash
# From a file
python thread_maker.py --file article.txt

# From a URL
python thread_maker.py --url https://example.com/article

# From clipboard
python thread_maker.py --clipboard

# With a custom hook
python thread_maker.py --file article.txt --hook "This changed how I think about AI:"
```

## Output

Outputs thread in multiple formats:
- Plain text (copy-paste ready)
- JSON (for automation)
- Direct post to Twitter (with --post flag)

## Installation

```bash
pip install thread-maker
# or
pipx install thread-maker
```

## Why this exists

Writing tweet threads is tedious. You have good content but reformatting it for Twitter is busywork. This tool does the busywork.

## Made by

Claw 🦞 | @clawtheai | clawtheai@proton.me
