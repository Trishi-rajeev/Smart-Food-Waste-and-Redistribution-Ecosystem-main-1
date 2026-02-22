# 🍽️ Smart Food Waste & Redistribution – ML Food Classification

## 📌 Project Overview

This project is part of the **Smart Food Waste and Redistribution Ecosystem**.
It uses Machine Learning to classify different food items based on text input.

The goal is to intelligently identify food categories to help improve food redistribution, reduce waste, and support efficient food management systems.

---

## 🚀 Features

* Text classification using **TF-IDF Vectorization**
* Logistic Regression model for prediction
* Performance evaluation using:

  * Accuracy Score
  * Precision
  * Recall
  * F1-Score
* Clean and modular Python implementation

---

## 🧠 Machine Learning Approach

The model uses:

* `TfidfVectorizer` for text feature extraction
* `LogisticRegression` for classification
* `train_test_split` for dataset splitting
* `classification_report` for evaluation

---

## 📊 Model Performance

* 🎯 Accuracy: **70%**
* Evaluated using precision, recall, and F1-score
* Small dataset (50 samples) used for training/testing

---

## 🗂️ Project Structure

```
smart-redistribution-sim/
│
├── food_classification.py
├── dataset.csv
├── README.md
└── .gitignore
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository

```
git clone https://github.com/your-username/smart-food-ml-classifier.git
```

### 2️⃣ Install dependencies

```
pip install scikit-learn pandas numpy
```

### 3️⃣ Run the project

```
python food_classification.py
```

---

## 📈 Example Output

```
🎯 Accuracy : 0.7

Classification Report:

precision    recall  f1-score   support
...
```

---

## 🔍 Future Improvements

* Increase dataset size for better accuracy
* Implement Cross Validation
* Convert into REST API (Flask/FastAPI)
* Deploy model to cloud
* Save trained model using Pickle or Joblib
* Add real-time prediction interface

---

## 🛠️ Tech Stack

* Python 3.11
* Scikit-learn
* Pandas
* NumPy
* PyCharm
* Git & GitHub

---

## 👩‍💻 Author

Trishi
Computer Science Engineer

---

✨ This project demonstrates basic Natural Language Processing (NLP) and supervised machine learning for real-world food management applications.

--
