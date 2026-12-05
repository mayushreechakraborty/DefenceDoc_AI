import json
from pathlib import Path
from core import expand_acronyms, summarize_extractive

data = [json.loads(x) for x in Path("data/test_set_100.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]
correct = 0
for item in data:
    found = expand_acronyms(item["text"])
    expected = item["expected_acronym"]
    got = next((x for x in found if x["acronym"] == expected and x["status"] == "expanded"), None)
    correct += bool(got)
print(f"Contextual acronym test: {correct}/{len(data)} = {correct/len(data):.1%}")
print("Note: this is a small, synthetic, rule-based smoke test, not a benchmark of a trained language model.")
demo = "The committee reviewed the proposal. The procurement case received Acceptance of Necessity. The vendor submitted its bid."
result = summarize_extractive(demo, 2)
source_sentences = {s.strip() for s in demo.split(".") if s.strip()}
print("Summary:", result["summary"])
print("Selected sentences are verbatim:", all(s in demo for s in result["selected_sentences"]))
