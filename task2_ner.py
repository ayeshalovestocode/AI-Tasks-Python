# task2_ner.py
# Named Entity Recognition (NER) using spaCy

import spacy

def run_ner():
    # Load small English model (make sure you've run: python -m spacy download en_core_web_sm)
    nlp = spacy.load("en_core_web_sm")

    # Example text
    text = "Barack Obama was born in Hawaii and served as the 44th President of the United States."

    # Process text with spaCy
    doc = nlp(text)

    # Extract named entities
    print("Named Entities, Phrases, and Labels:")
    for ent in doc.ents:
        print(f"{ent.text} --> {ent.label_}")

if __name__ == "__main__":
    run_ner()
