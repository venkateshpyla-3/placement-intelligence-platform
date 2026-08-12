from sentence_transformers import SentenceTransformer

_embedding_model = None


def load_embedding_model():
    """
    Load the Sentence Transformer model only when needed.
    The model is loaded once and reused for subsequent requests.
    """

    global _embedding_model

    if _embedding_model is None:
        print("Loading Sentence Transformer model...")

        _embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

        print("Sentence Transformer model loaded successfully.")

    return _embedding_model


def get_embedding_model():
    """
    Return the loaded embedding model.
    Load it automatically if it has not been loaded yet.
    """

    global _embedding_model

    if _embedding_model is None:
        return load_embedding_model()

    return _embedding_model