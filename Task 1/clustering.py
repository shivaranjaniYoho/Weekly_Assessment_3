
import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans

# Read cleaned data
df = pd.read_csv("tickets_clean.csv")

# Convert ticket text into numerical values
vectorizer = TfidfVectorizer()
X_tfidf = vectorizer.fit_transform(df["text"])

# Create 3 clusters
kmeans = KMeans(
    n_clusters=3,
    random_state=42,
    n_init=10
)

# Assign cluster numbers
df["Cluster"] = kmeans.fit_predict(X_tfidf)

print("========== KMEANS CLUSTERING ==========")

# Compare clusters with actual categories
for cluster in sorted(df["Cluster"].unique()):
    print("\nCluster:", cluster)

    print("Category distribution:")
    print(df[df["Cluster"] == cluster]["category"].value_counts())

# Show sample tickets
print("\n========== SAMPLE CLUSTER RESULTS ==========")
print(df[["text", "category", "Cluster"]].head(15))

# Save results
df.to_csv("tickets_clustered.csv", index=False)

print("\nClustered data saved successfully!")
