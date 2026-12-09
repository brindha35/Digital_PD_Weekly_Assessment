
def create_chunks(documents, chunk_size=30, overlap=5):
    """
    Split document text into smaller overlapping chunks.
    Preserve source and page/section information.
    """

    chunks = []

    for document in documents:
        words = document["text"].split()

        if not words:
            continue

        start = 0

        while start < len(words):
            end = start + chunk_size

            chunk_text = " ".join(words[start:end])

            chunks.append({
                "text": chunk_text,
                "source": document["source"],
                "page_or_section": document["page_or_section"]
            })

            if end >= len(words):
                break

            start = end - overlap

    return chunks
