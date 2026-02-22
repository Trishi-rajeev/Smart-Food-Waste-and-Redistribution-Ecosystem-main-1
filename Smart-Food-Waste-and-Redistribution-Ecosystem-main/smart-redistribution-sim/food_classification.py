import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, accuracy_score

df = pd.read_csv("data/sample_food_items_50_solid_corrected.csv")

X = df["description"]
y = df["type"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

vectorizer = TfidfVectorizer()
X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

model = LogisticRegression(max_iter=1000)
model.fit(X_train_vec, y_train)

y_pred = model.predict(X_test_vec)

print("\n🎯 Accuracy :", accuracy_score(y_test, y_pred))
print("\n📋 Classification Report :\n")
print(classification_report(y_test, y_pred))

with open("classification_report.txt", "w") as f:
    f.write(classification_report(y_test, y_pred))
    f.write(f"\nAccuracy: {accuracy_score(y_test, y_pred)}")
