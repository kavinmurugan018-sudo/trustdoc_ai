import streamlit as st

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
        st.info("Next, we’ll connect this button to the PDF search.")

st.subheader("Answer")
st.write("Your document-based answer will appear here.")

st.subheader("Evidence")
st.write("The supporting paragraph and exact page number will appear here.")
