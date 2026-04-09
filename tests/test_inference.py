from src.inference import SentimentModel


def test_model_predict():
    model = SentimentModel()
    text = "I like this lecture!"
    prediction = model.predict(text)
    assert prediction in ["positive", "neutral", "negative"]
