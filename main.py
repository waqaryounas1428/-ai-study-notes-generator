"""
AI Study Notes Generator
------------------------
Turns long study text into short notes, key points, keywords,
flashcards and practice questions. Pure Python, no API key needed.

How it works (easy to explain in an interview):
1. Split the text into sentences.
2. Count word frequency (ignoring common stop-words).
3. Score each sentence by the frequency of its important words.
4. Pick the highest-scoring sentences as the summary / key points.
5. Build flashcards and questions from those key sentences.

Run:
    python main.py --demo
    python main.py --file notes.txt
    python main.py            (paste your own text)
"""

import argparse
import re
from collections import Counter

STOP_WORDS = {
    "the", "a", "an", "and", "or", "but", "if", "then", "else", "when",
    "at", "by", "for", "with", "about", "into", "through", "after",
    "over", "between", "out", "against", "during", "without", "before",
    "under", "around", "among", "is", "are", "was", "were", "be", "been",
    "being", "have", "has", "had", "do", "does", "did", "will", "would",
    "can", "could", "should", "may", "might", "must", "shall", "to",
    "of", "in", "on", "it", "its", "this", "that", "these", "those",
    "i", "you", "he", "she", "we", "they", "them", "his", "her", "our",
    "their", "my", "your", "as", "from", "also", "than", "so", "such",
    "very", "just", "more", "most", "other", "some", "any", "each",
}

DEMO_TEXT = """
React is a JavaScript library used for building user interfaces.
React applications are made of components, and each component manages
its own state. When state changes, React re-renders only the parts of
the interface that need to change, which keeps the application fast.
Hooks such as useState and useEffect let developers use state and side
effects inside functional components. Props pass data from a parent
component to a child component, while state is data owned by a single
component. Node.js lets JavaScript run on the server, so one language
can power both the frontend and the backend. Express is a small web
framework for Node.js that makes building REST APIs simple. A REST API
uses HTTP methods such as GET, POST, PUT and DELETE to work with data.
Databases store application data permanently, and MongoDB stores data
as flexible JSON-like documents. Authentication verifies who a user is,
while authorization decides what that user is allowed to do. JWT tokens
are commonly used for authentication in modern web applications because
they are stateless and easy to verify on the server.
"""


def split_sentences(text):
    """Split text into clean sentences."""
    text = re.sub(r"\s+", " ", text.strip())
    parts = re.split(r"(?<=[.!?])\s+", text)
    return [p.strip() for p in parts if len(p.strip()) > 15]


def important_words(sentence):
    words = re.findall(r"[a-zA-Z][a-zA-Z\-]+", sentence.lower())
    return [w for w in words if w not in STOP_WORDS and len(w) > 2]


def word_frequencies(sentences):
    counter = Counter()
    for sentence in sentences:
        counter.update(important_words(sentence))
    return counter


def score_sentences(sentences, frequencies):
    """Score = sum of word frequencies, normalised by length."""
    scored = []
    for index, sentence in enumerate(sentences):
        words = important_words(sentence)
        if not words:
            continue
        score = sum(frequencies[w] for w in words) / len(words)
        scored.append((score, index, sentence))
    return scored


def summarise(sentences, count=3):
    frequencies = word_frequencies(sentences)
    ranked = sorted(score_sentences(sentences, frequencies), reverse=True)
    chosen = sorted(ranked[:count], key=lambda item: item[1])
    return [sentence for _, _, sentence in chosen]


def top_keywords(sentences, count=10):
    frequencies = word_frequencies(sentences)
    return [word for word, _ in frequencies.most_common(count)]


def make_flashcards(key_points):
    """Turn each key point into a simple question/answer card."""
    cards = []
    for point in key_points:
        words = important_words(point)
        if not words:
            continue
        topic = words[0].capitalize()
        cards.append({
            "question": f"What should you remember about {topic}?",
            "answer": point,
        })
    return cards


def make_quiz(key_points):
    """Blank out the most important word of each key point."""
    questions = []
    for point in key_points:
        words = important_words(point)
        if not words:
            continue
        frequencies = Counter(words)
        keyword = frequencies.most_common(1)[0][0]
        blanked = re.sub(rf"\b{re.escape(keyword)}\b", "_____",
                         point, count=1, flags=re.IGNORECASE)
        if blanked != point:
            questions.append({"question": blanked, "answer": keyword})
    return questions


def generate_notes(text):
    sentences = split_sentences(text)
    if len(sentences) < 3:
        return None
    key_points = summarise(sentences, count=min(5, len(sentences)))
    return {
        "sentence_count": len(sentences),
        "summary": " ".join(summarise(sentences, count=3)),
        "key_points": key_points,
        "keywords": top_keywords(sentences),
        "flashcards": make_flashcards(key_points),
        "quiz": make_quiz(key_points),
    }


def print_notes(notes):
    print("=" * 60)
    print("AI STUDY NOTES")
    print("=" * 60)
    print(f"\nOriginal sentences: {notes['sentence_count']}")
    print("\n--- Short Summary ---")
    print(notes["summary"])
    print("\n--- Key Points ---")
    for i, point in enumerate(notes["key_points"], 1):
        print(f"{i}. {point}")
    print("\n--- Keywords ---")
    print(", ".join(notes["keywords"]))
    print("\n--- Flashcards ---")
    for i, card in enumerate(notes["flashcards"], 1):
        print(f"{i}. Q: {card['question']}")
        print(f"   A: {card['answer']}")
    print("\n--- Practice Questions (fill the blank) ---")
    for i, item in enumerate(notes["quiz"], 1):
        print(f"{i}. {item['question']}")
        print(f"   Answer: {item['answer']}")
    print()


def main():
    parser = argparse.ArgumentParser(description="AI Study Notes Generator")
    parser.add_argument("--demo", action="store_true",
                        help="run with built-in demo text")
    parser.add_argument("--file", help="read study text from a .txt file")
    args = parser.parse_args()

    if args.demo:
        text = DEMO_TEXT
    elif args.file:
        with open(args.file, encoding="utf-8") as handle:
            text = handle.read()
    else:
        print("Paste your study text, then press Enter twice:")
        lines = []
        while True:
            line = input()
            if line == "" and lines and lines[-1] == "":
                break
            lines.append(line)
        text = "\n".join(lines)

    notes = generate_notes(text)
    if notes is None:
        print("Text is too short. Please give at least 3 full sentences.")
        return
    print_notes(notes)


if __name__ == "__main__":
    main()
