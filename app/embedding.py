from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

def embed_text(text: str) -> list[float]:
    """
    Function to generate embedding from text.

    Args:
        text (str): Text to generate embedding from.

    Returns:
        list[float]: Embedding of the text.
    """
    return model.encode(text).tolist()
