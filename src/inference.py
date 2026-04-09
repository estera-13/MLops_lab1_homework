from sentence_transformers import SentenceTransformer
import joblib


class SentimentModel:
    def __init__(self):
        self.embedder = SentenceTransformer("models/sentence_transformer.model")
        self.classifier = joblib.load("models/classifier.joblib")

    def predict(self, text: str) -> str:
        embedding = self.embedder.encode([text])
        pred = self.classifier.predict(embedding)[0]
        mapping = {0: "negative", 1: "neutral", 2: "positive"}
        return mapping[pred]
