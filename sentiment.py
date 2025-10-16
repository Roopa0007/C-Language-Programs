from textblob import TextBlob

print("💬 Simple Sentiment Analyzer")
print("-" * 30)

while True:
    text = input("\nEnter text (or 'exit' to quit): ")
    if text.lower() == 'exit':
        break
    blob = TextBlob(text)
    sentiment = blob.sentiment.polarity
    if sentiment > 0:
        print("😊 Positive Sentiment")
    elif sentiment < 0:
        print("😞 Negative Sentiment")
    else:
        print("😐 Neutral Sentiment")
