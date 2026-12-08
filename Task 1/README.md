# Data Audit and Model Evaluation

## 1. Project Objective

The objective of this project is to audit support ticket data, clean the data, compare a simple baseline with a machine learning model, and perform clustering to understand ticket similarities.

The dataset contains three support ticket categories:

- Billing
- Technical
- Account

## 2. Data Audit

Created a raw dataset containing 46 support tickets.

The dataset includes:
- Missing values
- Duplicate records
- Inconsistent category casing

### Audit Results

| Audit Check | Result |
|---|---:|
| Total records | 46 |
| Missing text values | 3 |
| Missing category values | 2 |
| Total missing values | 5 |
| Duplicate records | 8 before cleaning |

### Missing Percentage

| Column | Missing Percentage |
|---|---:|
| Text | 6.52% |
| Category | 4.35% |

## 3. Data Cleaning

The following cleaning steps were performed:

1. Removed rows containing missing values.
2. Standardized category names using title case.
3. Removed duplicate records.
4. Reset the row index.
5. Saved the cleaned data as `tickets_clean.csv`.

### Before and After Cleaning

| Description | Before | After |
|---|---:|---:|
| Total records | 46 | 38 |
| Missing values | 5 | 0 |
| Duplicate records | 3 | 0 |

The category distribution after cleaning:

| Category | Records |
|---|---:|
| Billing | 14 |
| Technical | 12 |
| Account | 12 |

## 4. Model Evaluation

Two approaches were compared.

### Baseline Model

The baseline model always predicts the most common category from the training data.

### TF-IDF + Logistic Regression

TF-IDF converts ticket text into numerical features.

Logistic Regression learns patterns from the training data and predicts the ticket category.

The dataset was divided using an 80/20 train-test split.

- Training records: 30
- Testing records: 8

### Model Results

| Metric | Baseline | Logistic Regression |
|---|---:|---:|
| Accuracy | 0.38 | 0.88 |
| Macro F1 | 0.18 | 0.89 |

### Baseline Confusion Matrix

```text
[[3 0 0]
 [2 0 0]
 [3 0 0]]
```

### Logistic Regression Confusion Matrix

```text
[[3 0 0]
 [0 2 0]
 [1 0 2]]
```

The Logistic Regression model correctly classified 7 out of 8 test records.

The model performed better than the baseline.

## 5. Misclassified Tickets

The original test set contained one misclassified ticket.

| Ticket | Actual | Predicted |
|---|---|---|
| Need help changing my profile picture | Account | Billing |

Reason: The model had limited training examples and did not learn enough account-related patterns for this ticket.

### Additional Cross-Validation Errors

Five-fold cross-validation was used to examine additional prediction errors.

| Ticket | Actual | Predicted |
|---|---|---|
| Please explain my monthly bill | Billing | Account |
| Application crashes when I login | Technical | Billing |
| I cannot reset my password page | Technical | Account |

These examples show that some words can appear in different support ticket categories, making classification difficult.

## 6. KMeans Clustering

KMeans clustering was performed using the same TF-IDF text representation without using category labels.

Three clusters were created.

### Cluster Results

| Cluster | Billing | Technical | Account | Total |
|---|---:|---:|---:|---:|
| 0 | 11 | 7 | 4 | 22 |
| 1 | 0 | 0 | 8 | 8 |
| 2 | 3 | 5 | 0 | 8 |

### Cluster Comparison

1. Cluster 0 contains mostly Billing tickets, along with Technical and Account tickets.
2. Cluster 1 contains only Account tickets, showing similar text patterns among these messages.
3. Cluster 2 contains mostly Technical tickets and some Billing tickets.

KMeans groups similar text without knowing the actual categories. Therefore, clusters do not always match the real categories.

The clustering results were saved in `tickets_clustered.csv`.

## 7. Decisions and Observations

- Missing records were removed because they did not contain enough information for classification.
- Duplicate records were removed to avoid repeated ticket information.
- Category names were standardized to maintain consistency.
- The baseline was used as a simple comparison.
- TF-IDF and Logistic Regression were selected because they work well for basic text classification.
- KMeans was used to explore text similarities without category labels.

## 8. Conclusion

The data audit identified missing values, duplicate records and inconsistent category names.

After cleaning, the dataset contained 38 records.

The Logistic Regression model achieved 0.88 accuracy and 0.89 Macro F1, performing better than the baseline model.

KMeans clustering identified groups of similar support tickets, although some clusters contained multiple real categories.

This experiment shows that traditional machine learning can be useful for automatically categorizing support tickets. However, the dataset is small, so more labelled examples are needed before using the model in a real company.
