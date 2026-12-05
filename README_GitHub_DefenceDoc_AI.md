# 🛡️ DefenceDoc AI

**An offline prototype for defence-document acronym assistance and source-grounded summarisation.**

DefenceDoc AI is a laptop-friendly Python prototype for two document-assistance tasks:
- Context-aware expansion of selected defence/procurement acronyms.
- Extractive summarisation that selects and copies sentences from supplied source text.

It also includes local PDF text extraction, a Streamlit interface, a command-line interface, and synthetic tests.

> **Important:** This is a rule-based baseline prototype, not a fine-tuned Small Language Model. It does not currently implement LoRA/QLoRA training, model quantisation, or learned semantic acronym disambiguation. Do not claim that it is a fine-tuned model.

## Features
- Runs locally after dependencies are installed; no hosted AI API is called.
- Small glossary: AoN, GSQR, QR, ToT, and L1.
- Leaves an acronym unchanged when the keyword-based context check is inconclusive.
- Extractive summaries copy selected source sentences verbatim.
- PDF text extraction with PyMuPDF.
- Streamlit UI, CLI, and unit tests.

## Requirements
- Windows 10/11, macOS, or Linux
- Python 3.10 or 3.11 (64-bit recommended)
- Internet access for initial dependency installation

## Installation (Windows PowerShell)

Open PowerShell in the project folder—the folder containing `app.py` and `requirements.txt`—then run:

```powershell
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

If PowerShell blocks virtual-environment activation, run this in the current terminal session and activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

Streamlit prints a local URL, usually `http://localhost:8501`. Open it in your browser.

## How to use

### Acronym Expander
1. Open **Acronym Expander**.
2. Paste public, unclassified sample text.
3. Click **Expand acronyms**.
4. Review the proposed expansions. `needs_context` means the app did not find enough keyword evidence and left the acronym unchanged.

### Fact-safe Summarizer
1. Open **Fact-safe Summarizer**.
2. Paste source text and choose the maximum sentence count.
3. Click **Create extractive summary**.
4. Compare the selected sentences with the original source.

### PDF Reader
1. Open **PDF Reader**.
2. Upload a PDF containing selectable text.
3. Review the extracted text.
4. Click **Summarize extracted PDF**.

Scanned/image-only PDFs are not OCR-processed. PDF table layout may not be preserved accurately.

## Tests and evaluation

```powershell
python -m unittest discover -s tests -v
python evaluate.py
```

The 100-item test set is synthetic and intended for regression testing only. Its score is not evidence of performance on real defence documents.

## Command-line usage

```powershell
python cli.py data\demo_defence.txt --mode expand
python cli.py data\demo_defence.txt --mode summarize --sentences 3
python cli.py path\to\document.pdf --mode summarize
```

## Project structure

```text
DefenceDoc_AI/
├── app.py
├── core.py
├── cli.py
├── evaluate.py
├── requirements.txt
├── README.md
├── REPORT.md
├── MODEL_CARD.md
├── INTERVIEW_NOTES.md
├── data/
│   ├── demo_defence.txt
│   └── test_set_100.jsonl
└── tests/
    └── test_core.py
```

## How it works

**Acronym expansion:** the app matches a fixed list of acronym tokens and checks a nearby text window for glossary hint words. If a hint is found, it proposes the configured expansion; otherwise it abstains. This is a keyword heuristic, not a trained classifier, and it can be wrong or incomplete.

**Summarisation:** the app splits text into sentence-like units, scores them using term frequency and a small lead-position preference, selects the requested number, restores source order, and copies the original sentences. This reduces invented wording but does not guarantee that all important facts are retained.

## Privacy and safe use
- Use only public, unclassified, appropriately licensed documents.
- Never upload classified, sensitive, personal, or restricted information.
- Verify every expansion and summary against the original source.
- Record the origin and licence of datasets and documents added to the project.
- Treat the output as document assistance requiring human review, not as authoritative procurement advice.

## Current limitations
- Only five acronyms are included.
- Keyword context matching can produce false positives or miss valid meanings.
- Sentence splitting can mishandle abbreviations and unusual formatting.
- PDF extraction may not preserve tables, headers, or footers.
- Scanned PDFs require OCR, which is not included.
- Extractive summaries may omit critical facts.
- No trained SLM, confidence calibration, or formal hallucination benchmark is included.

## Planned improvements
- Build a documented public/unclassified dataset with source and licence provenance.
- Split data by source document to reduce leakage.
- Add reviewed acronym annotations and context-sensitive evaluation.
- Fine-tune a permissively licensed open model of at most 3B parameters using LoRA/QLoRA.
- Compare the trained model with this baseline.
- Evaluate 8-bit/4-bit quantisation, memory use, latency, and quality changes.
- Improve table-aware PDF extraction and human-review escalation.

## Project documents
- [REPORT.md](REPORT.md) — technical report draft.
- [MODEL_CARD.md](MODEL_CARD.md) — system card, intended use, risks, and limitations.
- [INTERVIEW_NOTES.md](INTERVIEW_NOTES.md) — demo explanation and interview preparation.

## Contributions
Suggestions and issue reports are welcome. Include a minimal reproducible example. Do not attach confidential or restricted documents.

## License
No project licence has been specified. Before publishing or reusing this repository, choose a licence for your own code and verify the licences of third-party packages, models, and datasets you add.
