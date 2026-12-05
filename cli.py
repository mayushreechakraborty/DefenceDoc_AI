import argparse
from pathlib import Path
from core import expand_acronyms, replace_acronyms, summarize_extractive, extract_pdf

p = argparse.ArgumentParser(description="Offline DefenceDoc AI")
p.add_argument("file", nargs="?", help="Text or PDF file")
p.add_argument("--mode", choices=["expand", "summarize"], default="summarize")
p.add_argument("--sentences", type=int, default=5)
args = p.parse_args()
if not args.file:
    p.error("Provide a .txt or .pdf file")
path = Path(args.file)
text = extract_pdf(str(path)) if path.suffix.lower() == ".pdf" else path.read_text(encoding="utf-8")
if args.mode == "expand":
    print(replace_acronyms(text))
    print("\nMATCHES:", expand_acronyms(text))
else:
    print(summarize_extractive(text, args.sentences)["summary"])
