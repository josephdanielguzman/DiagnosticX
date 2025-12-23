# Joseph Guzman
# Nov 25, 2025
import spacy

def clean_text(text: list[str]) -> list[str]:
    """ Cleans text for model processing.
        Args:
            text(list[str]): list of strings to be processed.
        Returns:
            List of cleaned strings.
    """
    nlp = spacy.load('en_core_web_sm')
    filtered_text = []

    for doc in nlp.pipe([t.lower() for t in text]):
        tokens = [token.lemma_ for token in doc if not token.is_punct and not token.is_stop and not token.like_num]
        if tokens:
            filtered_text.append(" ".join(tokens))

    return filtered_text