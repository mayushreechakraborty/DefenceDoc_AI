"""Offline defence-document utilities. No network calls and no generative model."""
from __future__ import annotations
import re
from typing import Iterable

# Carefully scoped glossary. Meanings are candidate expansions; always inspect context.
GLOSSARY = {
    "AoN": {"expansion": "Acceptance of Necessity", "hints": ["procurement", "proposal", "capital acquisition", "necessity", "procurement case"]},
    "GSQR": {"expansion": "General Staff Qualitative Requirements", "hints": ["equipment", "army", "qualitative", "user requirement", "staff"]},
    "QR": {"expansion": "Qualitative Requirements", "hints": ["equipment", "specification", "procurement", "technical", "requirement"]},
    "ToT": {"expansion": "Transfer of Technology", "hints": ["technology", "licence", "manufacturing", "indigenous", "production"]},
    "L1": {"expansion": "Lowest-priced technically compliant bidder", "hints": ["bidder", "tender", "commercial", "financial", "price", "contract"]},
}
# Avoid expanding common short tokens unless their surrounding context is relevant.
TOKEN_RE = re.compile(r"\b(AoN|GSQR|QR|ToT|L1)\b", re.IGNORECASE)

def expand_acronyms(text: str) -> list[dict]:
    """Return contextual acronym matches; unknown/weak context is explicitly marked."""
    results = []
    for m in TOKEN_RE.finditer(text):
        token = m.group(0)
        canonical = next(k for k in GLOSSARY if k.lower() == token.lower())
        left, right = max(0, m.start()-100), min(len(text), m.end()+100)
        context = text[left:right]
        hints = GLOSSARY[canonical]["hints"]
        score = sum(1 for h in hints if h.lower() in context.lower())
        confident = score >= 1
        results.append({
            "acronym": canonical,
            "expansion": GLOSSARY[canonical]["expansion"] if confident else None,
            "status": "expanded" if confident else "needs_context",
            "context_score": score,
            "source_span": [m.start(), m.end()],
            "context": context.strip()
        })
    return results

def replace_acronyms(text: str) -> str:
    """Expand only context-supported occurrences; leave uncertain terms unchanged."""
    matches = expand_acronyms(text)
    out = text
    for item in reversed(matches):
        if item["status"] == "expanded":
            a, b = item["source_span"]
            out = out[:a] + f'{item["acronym"]} ({item["expansion"]})' + out[b:]
    return out

def _sentences(text: str) -> list[str]:
    # Conservative sentence splitter; keeps punctuation and avoids empty fragments.
    chunks = re.split(r'(?<=[.!?])\s+|\n+', text.strip())
    return [c.strip() for c in chunks if c.strip()]

def summarize_extractive(text: str, max_sentences: int = 5) -> dict:
    """Select verbatim source sentences; does not paraphrase or invent facts."""
    sentences = _sentences(text)
    if not sentences:
        return {"summary": "", "selected_sentences": [], "source_sentence_count": 0,
                "method": "extractive", "faithfulness_note": "No source text supplied."}
    # Rank by non-stopword term frequency and sentence position. Deterministic.
    stop = set("the a an and or but of to in on for with by from is are was were be been this that as at".split())
    words = re.findall(r"[A-Za-z0-9-]+", text.lower())
    freq = {}
    for w in words:
        if w not in stop and len(w) > 2:
            freq[w] = freq.get(w, 0) + 1
    scored = []
    for i, sentence in enumerate(sentences):
        sw = [w for w in re.findall(r"[A-Za-z0-9-]+", sentence.lower()) if w not in stop and len(w) > 2]
        score = sum(freq.get(w, 0) for w in sw) / max(len(sw), 1)
        # Small lead bias; stable tie-breaking preserves source order.
        score += max(0, 0.15 - i * 0.01)
        scored.append((score, i, sentence))
    chosen = sorted(sorted(scored, key=lambda x: (-x[0], x[1]))[:max(1, max_sentences)], key=lambda x: x[1])
    selected = [x[2] for x in chosen]
    return {"summary": " ".join(selected), "selected_sentences": selected,
            "source_sentence_count": len(sentences), "method": "extractive",
            "faithfulness_note": "Every summary sentence is copied verbatim from the supplied source. This reduces generation risk but does not guarantee that the selection preserves every important detail."}

def extract_pdf(path: str) -> str:
    """Extract text locally using PyMuPDF. Tables may require manual review."""
    try:
        import fitz
    except ImportError as exc:
        raise RuntimeError("PDF support needs PyMuPDF. Install with: pip install pymupdf") from exc
    doc = fitz.open(path)
    pages = []
    for number, page in enumerate(doc, 1):
        pages.append(f"\n[PAGE {number}]\n" + page.get_text("text", sort=True))
    return "\n".join(pages)
