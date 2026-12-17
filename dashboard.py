import streamlit as st
import fitz
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

st.set_page_config(page_title="TrustDoc AI", page_icon="📄", layout="wide")

st.title("📄 TrustDoc AI")
st.write("Ask a question and find the most relevant passage in a college PDF.")

pdf = st.file_uploader("Upload a text-based college PDF", type=["pdf"])
question = st.text_input(
    "Your question",
    placeholder="Example: What is the attendance requirement?"
)

if st.button("Find evidence"):
    if not pdf:
        st.warning("Upload a PDF first.")
    elif not question.strip():
        st.warning("Type a question first.")
    else:
        doc = fitz.open(stream=pdf.getvalue(), filetype="pdf")
        passages = []

        for page_number, page in enumerate(doc, start=1):
            blocks = page.get_text("blocks")
            for block in blocks:
                text = " ".join(block[4].split())
                if len(text) > 40:
                    passages.append((page_number, text))

        if not passages:
            st.error("No selectable text found. This PDF may be scanned.")
        else:
            texts = [text for page, text in passages]
            vectorizer = TfidfVectorizer(stop_words="english")
            vectors = vectorizer.fit_transform([question] + texts)
            scores = cosine_similarity(vectors[0:1], vectors[1:]).flatten()
            best = scores.argsort()[::-1][:3]

            if scores[best[0]] == 0:
                st.info("No close passage found. Try different words.")
            else:
                st.subheader("Best matching evidence")
                st.caption(
                    "This version shows matching source text; it does not generate "
                    "a new AI answer yet."
                )

                for index in best:
                    if scores[index] > 0:
                        page_number, text = passages[index]
                        st.markdown(f"**Page {page_number}**")
                        st.write(text)
                        st.divider()
