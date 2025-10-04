import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.cluster import KMeans

data = pd.read_csv(r"C:\Users\saraye tel\OneDrive\Desktop\ARCH_Roadmap\Datasets\Mall_Customers.csv")
df = pd.DataFrame(data)

# Drop Irrelavent columns
if "CustomerID" in df.columns:
    df = df.drop("CustomerID", axis=1)
    
# Find null values
null_0 = df.isnull().sum()
#print(null_0)

# Encode Gender column
ohe = OneHotEncoder(drop="first", sparse_output=False)
df["Gender"] = ohe.fit_transform(df["Gender"].values.reshape(-1, 1))
df = pd.DataFrame(df)

# scale the numerical data
scaler = StandardScaler()
num_cols = ["Age", "Annual Income (k$)", "Spending Score (1-100)"]
df[num_cols] = scaler.fit_transform(df[num_cols])

# EDA
# Explore distributions of income, spending score, age
plt.figure(figsize=(15, 5))
plt.subplot(1, 3, 1)
sns.histplot(df["Annual Income (k$)"], kde=True, bins=20)
plt.title("Distribution of Annual Income")

plt.subplot(1, 3, 2)
sns.histplot(df["Spending Score (1-100)"], kde=True, bins=20)
plt.title("Distribution of Spending Score")

plt.subplot(1, 3, 3)
sns.histplot(df["Age"], kde=True, bins=20)
plt.title("Distribution of Age")
plt.tight_layout()
plt.show()

# Income vs Spending Core
plt.figure(figsize=(10, 5))

plt.subplot(1,2,1)
sns.scatterplot(
    x=df["Annual Income (k$)"],
    y=df["Spending Score (1-100)"]
)
plt.title("Annual Income vs Spending Score")

plt.subplot(1,2,2)
sns.scatterplot(
    x=df["Age"],
    y=df["Spending Score (1-100)"]
)
plt.title("Age vs Spending Score")

plt.tight_layout()
plt.show()

# Elbow Method
inertia = []
K = range(1, 11)
for k in K:
    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
    kmeans.fit(df)
    inertia.append(kmeans.inertia_)

# Plot Elbow Curve
plt.figure(figsize=(8,5))
plt.plot(K, inertia, 'bo-')
plt.xlabel('Number of clusters (k)')
plt.ylabel('Inertia')
plt.title('Elbow Method For Optimal k')
plt.show()

# Train KMeans with chosen k
kmeans = KMeans(n_clusters=5, random_state=42, n_init=10)
df["Cluster"] = kmeans.fit_predict(df)

# Visualize clusters (Income vs Spending Score)
plt.figure(figsize=(8,6))
sns.scatterplot(
    x=df["Annual Income (k$)"],
    y=df["Spending Score (1-100)"],
    hue=df["Cluster"],
    palette="Set2",
    s=100
)
plt.title("Customer Segments based on Income & Spending")
plt.show()

# Interpret clusters (e.g., High Income–Low Spend vs Low Income–High Spend)
cluster_centers = pd.DataFrame(
    kmeans.cluster_centers_, 
    columns=["Gender","Age","Annual Income (k$)","Spending Score (1-100)"]
)
print(cluster_centers)

# This tells you the average Age, Income, Spending for each cluster → then you can name them 
# (e.g. High Income–Low Spending, Young Big Spenders, etc.).