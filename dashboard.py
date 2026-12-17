import streamlit as st
import fitz

st.set_page_config(page_title="TrustDoc AI", page_icon="📄", layout="wide")

st.title("📄 TrustDoc AI")
st.write("Ask questions about a college document and check the evidence.")

st.sidebar.header("Document")
pdf = st.sidebar.file_uploader("Upload a college PDF", type=["pdf"])

if pdf:
    st.sidebar.success(f"Selected: {pdf.name}")
else:
    st.sidebar.info("Upload a public college PDF to begin.")

st.subheader("Ask a question")
question = st.text_input(
    "Your question",
    placeholder="Example: What is the attendance requirement?"
)
if st.button("Find answer"):
    if not pdf:
        st.warning("Upload a PDF first.")
    elif not question:
        st.warning("Type a question first.")
    else:
        document = fitz.open(stream=pdf.getvalue(), filetype="pdf")
        matches = []

        for page_number, page in enumerate(document, start=1):
            paragraphs = page.get_text("text").split("\n\n")

            for paragraph in paragraphs:
                paragraph = " ".join(paragraph.split())
                if paragraph and any(
                    word.lower() in paragraph.lower()
                    for word in question.split()
                    if len(word) > 3
                ):
                    matches.append((page_number, paragraph))

        if matches:
            st.subheader("Matching evidence")
            for page_number, paragraph in matches[:5]:
                st.markdown(f"**Page {page_number}**")
                st.write(paragraph)
        else:
            st.info("No matching paragraph found. Try different words.")
