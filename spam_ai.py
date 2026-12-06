from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

messages = [
    'hi',
    "send me homework",
    'when next video',
    'win iphone now! click on the url',
    'warning! your account has blocked, enter your password here',
    'free money now, click here'
]
labels = [0, 0, 0, 1, 1, 1]

vectorizer = CountVectorizer()
X = vectorizer.fit_transform(messages)


model = MultinomialNB()
model.fit(X, labels)

test_msg = input('enter anyone message: ')
test_vector = vectorizer.transform([test_msg])
prediction = model.predict(test_vector)

if prediction[0] == 1:
    print('spam/skam')
else:
    print('all is okay')
    