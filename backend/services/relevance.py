# Minimum similarity score required
RELEVANCE_THRESHOLD = 0.50


def filter_relevant_chunks(chunks):
    """
    Keep only document chunks that are sufficiently relevant.
    """

    relevant_chunks = []

    for chunk in chunks:

        score = chunk.get("score", 0)

        if score >= RELEVANCE_THRESHOLD:
            relevant_chunks.append(chunk)

    return relevant_chunks


def check_relevance(chunks):
    """
    Check whether relevant document information exists.
    """

    relevant_chunks = filter_relevant_chunks(chunks)

    if relevant_chunks:
        return True

    return False