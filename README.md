# AI Study Notes Generator

Turn long study text into short notes, key points, keywords, flashcards
and practice questions — in pure Python, with **no API key needed**.

## Features

- Extractive summary (picks the most important sentences)
- Key points list
- Top keywords
- Flashcards (question / answer)
- Fill-in-the-blank practice questions
- Works on demo text, a `.txt` file, or text you paste

## How it works

1. The text is split into sentences.
2. Word frequency is counted, ignoring common stop-words.
3. Each sentence is scored by the frequency of its important words.
4. The highest-scoring sentences become the summary and key points.
5. Flashcards and quiz questions are built from those key points.

This is the same basic idea behind extractive summarisation in NLP,
so it is easy to explain in an interview.

## Run it

```bash
python main.py --demo
python main.py --file notes.txt
python main.py
```

## Example

Input: a paragraph about React, Node.js and REST APIs.

Output: a 3-sentence summary, 5 key points, keywords such as
`react, component, state, data`, flashcards, and practice questions
with one keyword blanked out.

## Tech

- Python 3 (standard library only: `argparse`, `re`, `collections`)
- No external packages, no API key

## Author

Waqar Younas — Full-Stack Developer (React.js, Node.js, Python/FastAPI)
GitHub: https://github.com/waqaryounas1428
