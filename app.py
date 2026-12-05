import streamlit as st
from core import expand_acronyms, replace_acronyms, summarize_extractive, extract_pdf

st.set_page_config(page_title="DefenceDoc AI", page_icon="🛡️", layout="wide")
st.title("🛡️ DefenceDoc AI")
st.caption("Offline prototype • Defence acronym assistance • Extractive, source-grounded summaries")
st.info("Privacy: documents are processed locally by this app. Do not upload classified, sensitive, or real restricted material.")
tab1, tab2, tab3 = st.tabs(["Acronym Expander", "Fact-safe Summarizer", "PDF Reader"])
with tab1:
    text = st.text_area("Paste defence/procurement text", height=220, key="acronym_text",
        placeholder="Example: The procurement case received AoN after review of the GSQR.")
    if st.button("Expand acronyms", key="expand"):
        matches = expand_acronyms(text)
        st.text_area("Expanded text (uncertain terms remain unchanged)", replace_acronyms(text), height=180)
        if matches:
            st.dataframe(matches, use_container_width=True)
        else:
            st.write("No supported glossary acronym found.")
with tab2:
    source = st.text_area("Paste source document text", height=260, key="summary_text")
    n = st.slider("Maximum sentences", 1, 12, 5)
    if st.button("Create extractive summary"):
        result = summarize_extractive(source, n)
        st.text_area("Summary", result["summary"], height=180)
        st.caption(result["faithfulness_note"])
        st.write(f"Source sentences: {result['source_sentence_count']} • Selected: {len(result['selected_sentences'])}")
with tab3:
    uploaded = st.file_uploader("Choose a PDF (processed locally)", type=["pdf"])
    if uploaded:
        import tempfile, os
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            tmp.write(uploaded.getvalue()); name = tmp.name
        try:
            extracted = extract_pdf(name)
            st.text_area("Extracted text", extracted, height=350)
            if st.button("Summarize extracted PDF"):
                st.write(summarize_extractive(extracted, 6)["summary"])
        except Exception as e:
            st.error(str(e))
        finally:
            try: os.unlink(name)
            except OSError: pass
st.divider()
st.caption("Prototype limitations: glossary coverage is deliberately narrow; contextual matching is heuristic; extractive summaries can omit key facts. Human review is required.")
