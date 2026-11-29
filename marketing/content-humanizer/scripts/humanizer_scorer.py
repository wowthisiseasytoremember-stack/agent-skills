#!/usr/bin/env python3
"""Editorial pattern triage; legacy numeric fields are retained for compatibility only."""

import sys
import re
import json
import math
from collections import Counter

# ── Sample content for zero-config demo ──────────────────────────────────────
SAMPLE_HUMAN = """
We tried to fix our churn problem the wrong way for about a year. 

We threw money at marketing, assumed acquisition would outpace loss, and avoided looking at the actual numbers. It didn't work. Churn stayed flat at 8% monthly, which sounds manageable until you realize that's 65% annual churn. We were filling a leaky bucket with a garden hose.

The breakthrough — if you can call it that — was embarrassingly simple: we actually talked to the customers who left.

Not the ones who complained. The ones who quietly disappeared. We called 30 churned accounts over two weeks. You know what most of them said? They didn't hate the product. They just... forgot about it. It was solving a problem they cared about once, and then stopped caring about.

So we rebuilt our onboarding around one question: what would make this impossible to ignore? Not "valuable" — people know it's valuable. Impossible to ignore.

Three months later, 30-day activation was up 40%. Churn dropped to 4.5%.

The lesson wasn't about product or pricing. It was about habit formation. And we were terrible at it.
"""

SAMPLE_AI = """
It is crucial to leverage data-driven insights in order to effectively navigate the challenges of customer retention in the competitive SaaS landscape. Furthermore, by implementing robust onboarding strategies, organizations can ensure that users achieve maximum value from the product, thereby significantly reducing churn rates.

To facilitate this process, it's important to note that companies should delve into their customer behavior data to identify patterns and trends. Moreover, by fostering meaningful connections with customers and ensuring comprehensive support throughout their journey, businesses can cultivate lasting relationships that drive long-term success.

In conclusion, the implementation of these holistic strategies will empower organizations to streamline their customer success operations and achieve sustainable growth in an increasingly competitive marketplace.
"""


# ── AI vocabulary signals ─────────────────────────────────────────────────────
AI_VOCABULARY = [
    # The notorious list
    "delve", "delve into", "delves", "delving",
    "landscape",
    "crucial", "vital", "pivotal",
    "leverage", "leveraging", "leveraged",
    "robust",
    "comprehensive",
    "holistic",
    "foster", "fosters", "fostering",
    "facilitate", "facilitates", "facilitating",
    "navigate", "navigating",
    "ensure", "ensures", "ensuring",
    "utilize", "utilizing", "utilizes",
    "furthermore", "moreover",
    "innovative", "cutting-edge",
    "seamless", "seamlessly",
    "empower", "empowers", "empowering",
    "streamline", "streamlines", "streamlining",
    "cultivate", "cultivating",
    "paradigm",
    "ecosystem",
    "synergy",
    "in conclusion",
    "in summary",
    "to summarize",
]

HEDGING_PHRASES = [
    "it is important to note",
    "it's important to note",
    "it should be noted",
    "it is worth mentioning",
    "it's worth mentioning",
    "it goes without saying",
    "needless to say",
    "in many cases",
    "in most cases",
    "in certain cases",
    "in most instances",
    "in many instances",
    "generally speaking",
    "for the most part",
    "this may vary",
    "results may differ",
    "one might argue",
    "it can be argued",
    "there are various",
    "there are many",
    "it is crucial to",
    "it's crucial to",
]

PASSIVE_PATTERNS = [
    r'\b(is|are|was|were|be|been|being)\s+(being\s+)?\w+ed\b',
    r'\b(can|could|should|would|may|might|must)\s+be\s+\w+ed\b',
]

VAGUE_AUTHORITY = [
    "studies show",
    "research suggests",
    "research shows",
    "experts agree",
    "experts say",
    "many companies",
    "leading brands",
    "it has been shown",
    "according to research",
    "data suggests",
    "evidence suggests",
]


# ── Scoring functions ─────────────────────────────────────────────────────────

def phrase_counts(text: str, phrases: list[str]) -> list[tuple[str, int]]:
    """Count nonoverlapping whole phrases, preferring the longest match."""
    terms = sorted(set(phrases), key=lambda value: (-len(value), value))
    if not terms:
        return []
    pattern = re.compile(r"\b(?:" + "|".join(map(re.escape, terms)) + r")\b", re.IGNORECASE)
    counts = Counter(match.group(0).lower() for match in pattern.finditer(text))
    return counts.most_common()


def score_ai_vocabulary(text: str) -> dict:
    """Legacy weight for vocabulary matches; not a quality or origin judgment."""
    words_total = max(1, len(re.findall(r'\b\w+\b', text)))

    hits = phrase_counts(text, AI_VOCABULARY)

    total_hits = sum(c for _, c in hits)
    density = total_hits / (words_total / 100)  # per 100 words

    # Score: 0 hits = 25, scales down
    if total_hits == 0:
        score = 25
    elif total_hits <= 2:
        score = 20
    elif total_hits <= 5:
        score = 14
    elif total_hits <= 10:
        score = 8
    elif total_hits <= 15:
        score = 3
    else:
        score = 0

    return {
        "score": score,
        "max": 25,
        "ai_word_hits": total_hits,
        "density_per_100_words": round(density, 2),
        "flagged_terms": [f for f, _ in hits[:10]],  # top 10 for display
    }


def score_sentence_variance(text: str) -> dict:
    """Legacy sentence-length variation weight."""
    sentences = re.split(r'[.!?]+', text)
    sentences = [s.strip() for s in sentences if len(s.split()) >= 3]

    if len(sentences) < 3:
        return {"score": 10, "max": 20, "std_dev": 0, "avg_length": 0, "note": "too few sentences to score"}

    lengths = [len(s.split()) for s in sentences]
    avg = sum(lengths) / len(lengths)
    variance = sum((l - avg) ** 2 for l in lengths) / len(lengths)
    std_dev = math.sqrt(variance)

    # Good human writing has std_dev of 8-15 for mixed content
    if std_dev >= 12:
        score = 20
    elif std_dev >= 8:
        score = 16
    elif std_dev >= 5:
        score = 10
    elif std_dev >= 3:
        score = 5
    else:
        score = 0  # very robotic: all sentences same length

    return {
        "score": score,
        "max": 20,
        "std_dev": round(std_dev, 1),
        "avg_length": round(avg, 1),
        "min_length": min(lengths),
        "max_length": max(lengths),
    }


def score_passive_voice(text: str) -> dict:
    """Legacy weight for possible passive constructions."""
    sentences = re.split(r'[.!?]+', text)
    sentences = [s.strip() for s in sentences if s.strip()]
    n_sentences = max(1, len(sentences))

    passive_count = 0
    for pattern in PASSIVE_PATTERNS:
        passive_count += len(re.findall(pattern, text, re.IGNORECASE))

    passive_ratio = passive_count / n_sentences

    if passive_ratio < 0.1:
        score = 20
    elif passive_ratio < 0.2:
        score = 16
    elif passive_ratio < 0.3:
        score = 10
    elif passive_ratio < 0.4:
        score = 5
    else:
        score = 0

    return {
        "score": score,
        "max": 20,
        "passive_count": passive_count,
        "passive_ratio": round(passive_ratio, 2),
        "passive_pct": f"{round(passive_ratio * 100)}%",
    }


def score_hedging(text: str) -> dict:
    """Legacy weight for hedge phrases; uncertainty can be appropriate."""
    hits = phrase_counts(text, HEDGING_PHRASES)

    total_hedges = sum(c for _, c in hits)

    if total_hedges == 0:
        score = 15
    elif total_hedges == 1:
        score = 12
    elif total_hedges == 2:
        score = 8
    elif total_hedges == 3:
        score = 4
    else:
        score = 0

    vague_hits = sum(count for _, count in phrase_counts(text, VAGUE_AUTHORITY))

    return {
        "score": score,
        "max": 15,
        "hedge_count": total_hedges,
        "vague_authority_count": vague_hits,
        "flagged_phrases": [f for f, _ in hits],
    }


def score_em_dashes(text: str) -> dict:
    """Legacy dash-frequency weight; no authorship inference."""
    # Count em-dashes (—) and double-hyphen (--) used as em-dash
    em_count = text.count('—') + text.count('--')
    word_count = max(1, len(re.findall(r'\b\w+\b', text)))
    per_100 = em_count / (word_count / 100)

    if per_100 < 0.5:
        score = 10  # none or very rare: fine
    elif per_100 < 1.5:
        score = 8   # occasional: good
    elif per_100 < 3:
        score = 5   # frequent: suspicious
    elif per_100 < 5:
        score = 2   # overuse: likely AI
    else:
        score = 0   # compulsive: AI fingerprint

    return {
        "score": score,
        "max": 10,
        "em_dash_count": em_count,
        "per_100_words": round(per_100, 2),
    }


def score_paragraph_variety(text: str) -> dict:
    """Legacy paragraph-length variation weight."""
    paragraphs = [p.strip() for p in text.split('\n\n') if p.strip() and not p.startswith('#')]
    if len(paragraphs) < 3:
        return {"score": 5, "max": 10, "note": "too few paragraphs to score"}

    lengths = [len(p.split()) for p in paragraphs]
    avg = sum(lengths) / len(lengths)
    variance = sum((l - avg) ** 2 for l in lengths) / len(lengths)
    std_dev = math.sqrt(variance)

    # Has any single-sentence paragraphs? (hallmark of human writing)
    has_short = any(l <= 15 for l in lengths)
    has_long = any(l >= 80 for l in lengths)

    score = 0
    if std_dev >= 30:
        score += 5
    elif std_dev >= 15:
        score += 3
    elif std_dev >= 5:
        score += 1

    if has_short:
        score += 3
    if has_long and std_dev >= 15:
        score += 2

    score = min(10, score)
    return {
        "score": score,
        "max": 10,
        "paragraph_count": len(paragraphs),
        "paragraph_std_dev": round(std_dev, 1),
        "has_short_paragraphs": has_short,
        "avg_paragraph_words": round(avg, 1),
    }


# ── Main scoring ──────────────────────────────────────────────────────────────

def score_humanity(text: str) -> dict:
    """Compatibility API: legacy heuristic values, not an authorship or quality assessment."""
    sections = {
        "ai_vocabulary": score_ai_vocabulary(text),
        "sentence_variance": score_sentence_variance(text),
        "passive_voice": score_passive_voice(text),
        "hedging": score_hedging(text),
        "em_dashes": score_em_dashes(text),
        "paragraph_variety": score_paragraph_variety(text),
    }
    total = sum(section["score"] for section in sections.values())
    return {
        "humanity_score": total,  # Deprecated compatibility key; do not use as a gate.
        "label": "Editorial review signals only",
        "score_version": "legacy-heuristic-v2",
        "interpretation": "Not an authorship probability, quality score, or rewrite threshold.",
        "word_count": len(re.findall(r"\b\w+\b", text)),
        "sections": sections,
    }


def print_report(result: dict, label: str = "") -> None:
    """Report observations without asserting provenance or prescribing arbitrary edits."""
    print("EDITORIAL PATTERN REVIEW")
    if label:
        print(f"Input: {label}")
    print(result["interpretation"])
    print(f"Words: {result['word_count']}")
    s = result["sections"]
    v, sv, pv = s["ai_vocabulary"], s["sentence_variance"], s["passive_voice"]
    hg, em, pg = s["hedging"], s["em_dashes"], s["paragraph_variety"]
    print(f"Vocabulary matches: {v['ai_word_hits']} ({v['density_per_100_words']}/100 words)")
    print(f"Matched terms: {', '.join(v['flagged_terms']) or 'none'}")
    print(f"Sentence length variation: {sv.get('note', sv['std_dev'])}")
    print(f"Possible passive constructions: {pv['passive_count']}")
    print(f"Hedge phrase matches: {hg['hedge_count']}")
    print(f"Authority phrase matches: {hg['vague_authority_count']}")
    print(f"Dash-pattern matches: {em['em_dash_count']}")
    print(f"Paragraph variation: {pg.get('note', pg.get('paragraph_std_dev'))}")
    print("Inspect the flagged passages in context. Preserve justified uncertainty, "
          "technical terms, intentional voice, and verified evidence.")


def main():
    import argparse

    parser = argparse.ArgumentParser(description="Surface editorial patterns for contextual review, not AI detection.")
    parser.add_argument("file", nargs="?", default=None,
                        help="Plain reader-facing text file. Omit for synthetic examples.")
    parser.add_argument("--json", action="store_true", help="Also output structured signals and deprecated compatibility fields.")
    args = parser.parse_args()

    if args.file is None:
        for text, label in [(SAMPLE_HUMAN, "Synthetic example A"), (SAMPLE_AI, "Synthetic example B")]:
            result = score_humanity(text)
            print_report(result, label)
            if args.json:
                print(json.dumps(result, indent=2))
    else:
        try:
            with open(args.file, "r", encoding="utf-8") as f:
                text = f.read()
        except OSError as error:
            print(f"Cannot read input: {error}", file=sys.stderr)
            sys.exit(1)
        result = score_humanity(text)
        print_report(result, args.file)
        if args.json:
            print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
