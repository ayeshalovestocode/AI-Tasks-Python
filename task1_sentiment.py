# task1_sentiment.py
# Sentiment Analysis using Hugging Face Transformers

from transformers import pipeline

def run_sentiment_analysis():
    # Load sentiment-analysis pipeline
    classifier = pipeline("sentiment-analysis")

    # Example sentences
    sentences = [
        "I love using AI, it makes my life easier!",
        "This is the worst product I have ever bought.",
        "The movie was okay, not too good, not too bad."
    ]

    # Analyze sentiments
    for sentence in sentences:
        result = classifier(sentence)[0]
        print(f"Text: {sentence}")
        print(f"Label: {result['label']} | Score: {result['score']:.4f}\n")

if __name__ == "__main__":
    run_sentiment_analysis()
