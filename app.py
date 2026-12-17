import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from pdf_processor import extract_pdf_text

st.set_page_config(
    page_title="TrustDoc AI",
    page_icon="📚"
)

st.title("📚 TRUSTDOC AI")
st.subheader("PDF Question Answering with Evidence")

uploaded_file = st.file_uploader(
    "Upload your college PDF",
    type=["pdf"]
)

if uploaded_file:

    passages = extract_pdf_text(
        uploaded_file.getvalue(),
        uploaded_file.name
    )

    st.success("PDF uploaded successfully!")

    st.write("Total passages:", len(passages))

    question = st.text_input(
        "Ask a question about your PDF"
    )

    if st.button("Ask TrustDoc AI"):

        if not question.strip():
            st.warning("Enter a question first.")

        elif not passages:
            st.warning("No readable text found.")

        else:
            documents = [
                item["text"] for item in passages
            ]

            vectorizer = TfidfVectorizer(
                stop_words="english",
                ngram_range=(1, 2)
            )

            vectors = vectorizer.fit_transform(
                documents
            )

            query = vectorizer.transform([question])

            scores = cosine_similarity(
                query, vectors
            ).flatten()

            best = scores.argmax()

            if scores[best] < 0.05:

                st.error(
                    "Not found in the documents."
                )

            else:

                result = passages[best]

                st.subheader("💡 Answer")

                st.write(result["text"])

                st.subheader("📖 Source Evidence")

                st.write(
                    "Source:", result["source"]
                )

                st.write(
                    "Page:", result["page"]
                )

                st.info(result["text"])
