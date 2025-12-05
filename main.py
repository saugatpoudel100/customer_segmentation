"""
main.py
This file loads customer data, preprocesses it, applies K-Means clustering,
and visualizes the customer segments.
"""

# ------------------- Step 1: Import libraries -------------------
import pandas as pd                 # Data handling
import numpy as np                  # Numerical operations
from sklearn.preprocessing import StandardScaler   # Feature scaling
from sklearn.cluster import KMeans                 # K-Means clustering
import matplotlib.pyplot as plt                    # Plotting
import seaborn as sns                              # Beautiful plots

# ------------------- Step 2: Load dataset -------------------
df = pd.read_csv('customers.csv')
print("Dataset Preview:")
print(df.head())

# ------------------- Step 3: Select features -------------------
# Choose features for clustering
X = df[['Age', 'Annual Income (k$)', 'Spending Score (1-100)']]

# ------------------- Step 4: Scale the features -------------------
# Scaling is important for K-Means because it uses distance
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# ------------------- Step 5: Find optimal number of clusters -------------------
inertia = []
K_range = range(1, 11)  # Test 1 to 10 clusters

for k in K_range:
    kmeans = KMeans(n_clusters=k, random_state=42)
    kmeans.fit(X_scaled)
    inertia.append(kmeans.inertia_)

# Plot elbow graph
plt.figure(figsize=(8, 5))
plt.plot(K_range, inertia, marker='o')
plt.title("Elbow Method - Find Optimal K")
plt.xlabel("Number of Clusters (K)")
plt.ylabel("Inertia")
plt.show()

# ------------------- Step 6: Fit final K-Means model -------------------
# From elbow method, let's choose K=4
kmeans = KMeans(n_clusters=4, random_state=42)
df['Cluster'] = kmeans.fit_predict(X_scaled)

print("Clustered Data Preview:")
print(df.head())

# ------------------- Step 7: Visualize clusters -------------------
plt.figure(figsize=(8, 6))
sns.scatterplot(
    x='Annual Income (k$)',
    y='Spending Score (1-100)',
    hue='Cluster',
    data=df,
    palette='viridis',
    s=100
)
plt.title("Customer Segmentation - K-Means")
plt.xlabel("Annual Income (k$)")
plt.ylabel("Spending Score (1-100)")
plt.show()
