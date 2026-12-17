import fitz


def extract_pdf_text(pdf_bytes, filename):

    document = fitz.open(
        stream=pdf_bytes,
        filetype="pdf"
    )

    passages = []

    for page_number, page in enumerate(document, start=1):

        blocks = page.get_text("blocks")

        for block in blocks:

            text = block[4].strip()

            if not text:
                continue

            if len(text) < 20:
                continue

            passages.append({
                "text": text,
                "page": page_number,
                "source": filename
            })

    document.close()

    return passages
