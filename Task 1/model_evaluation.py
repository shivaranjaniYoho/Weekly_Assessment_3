
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score, confusion_matrix
from sklearn.model_selection import cross_val_predict, StratifiedKFold
from sklearn.pipeline import Pipeline

# Read cleaned data
df = pd.read_csv("tickets_clean.csv")

X = df["text"]
y = df["category"]

# Split data into training and testing
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("Training records:", len(X_train))
print("Testing records:", len(X_test))

# ==================================
# BASELINE MODEL
# ==================================

# Find most common category
most_common_category = y_train.mode()[0]

# Predict the same category for all test records
baseline_predictions = [most_common_category] * len(y_test)

print("\n========== BASELINE RESULTS ==========")

baseline_accuracy = accuracy_score(
    y_test, baseline_predictions
)

baseline_f1 = f1_score(
    y_test,
    baseline_predictions,
    average="macro",
    zero_division=0
)

print("Accuracy:", round(baseline_accuracy, 2))
print("Macro F1:", round(baseline_f1, 2))

print("Confusion Matrix:")
print(confusion_matrix(
    y_test,
    baseline_predictions,
    labels=["Billing", "Technical", "Account"]
))

# ==================================
# TF-IDF + LOGISTIC REGRESSION
# ==================================

# Convert text into numerical values
vectorizer = TfidfVectorizer()

X_train_tfidf = vectorizer.fit_transform(X_train)
X_test_tfidf = vectorizer.transform(X_test)

# Train Logistic Regression
model = LogisticRegression(max_iter=1000)

model.fit(X_train_tfidf, y_train)

# Make predictions
model_predictions = model.predict(X_test_tfidf)

print("\n========== ML MODEL RESULTS ==========")

model_accuracy = accuracy_score(
    y_test, model_predictions
)

model_f1 = f1_score(
    y_test,
    model_predictions,
    average="macro"
)

print("Accuracy:", round(model_accuracy, 2))
print("Macro F1:", round(model_f1, 2))

print("Confusion Matrix:")
print(confusion_matrix(
    y_test,
    model_predictions,
    labels=["Billing", "Technical", "Account"]
))


# ==================================
# MISCLASSIFIED TICKETS
# ==================================

print("\n========== MISCLASSIFIED TICKETS ==========")

results = pd.DataFrame({
    "Ticket": X_test.values,
    "Actual": y_test.values,
    "Predicted": model_predictions
})

wrong_predictions = results[
    results["Actual"] != results["Predicted"]
]

print(wrong_predictions.to_string(index=False))


# ==================================
# ADDITIONAL ERRORS USING CROSS-VALIDATION
# ==================================

print("\n========== CROSS-VALIDATION ERRORS ==========")

pipeline = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("model", LogisticRegression(max_iter=1000))
])

cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

cv_predictions = cross_val_predict(
    pipeline,
    X,
    y,
    cv=cv
)

cv_results = pd.DataFrame({
    "Ticket": X.values,
    "Actual": y.values,
    "Predicted": cv_predictions
})

cv_errors = cv_results[
    cv_results["Actual"] != cv_results["Predicted"]
]

print(cv_errors.head(3).to_string(index=False))
