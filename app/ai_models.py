from sentence_transformers import SentenceTransformer

_embedding_model = None


def load_embedding_model():
    """
    Load the Sentence Transformer model once when the application starts.
    """

    global _embedding_model

    if _embedding_model is None:
        print("Loading Sentence Transformer model...")

        _embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

        print("Sentence Transformer model loaded successfully.")


def get_embedding_model():
    """
    Return the loaded embedding model.
    """

    if _embedding_model is None:
        raise RuntimeError(
            "Embedding model has not been loaded. "
            "Call load_embedding_model() during application startup."
        )

    return _embedding_model