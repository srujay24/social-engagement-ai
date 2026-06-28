from textblob import TextBlob

text = "This inspired me"

analysis = TextBlob(text)

print(analysis.sentiment)