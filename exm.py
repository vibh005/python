from sklearn.tree import DecisionTreeClassifier

# Features: [has_link, has_offer_words, unknown_sender]
X = [
    [1, 1, 1],
    [1, 0, 1],
    [0, 1, 1],
    [0, 0, 0],
    [1, 1, 0],
    [0, 0, 0]
]

# Labels: 1 = Spam, 0 = Not Spam
y = [1, 1, 1, 0, 1, 0]

model = DecisionTreeClassifier(random_state=42)
model.fit(X, y)

new_email = [[0, 0, 0]]   # has link, has offer words, unknown sender
prediction = model.predict(new_email)

print("Spam" if prediction[0] == 1 else "Not Spam")