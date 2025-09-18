# Task: Data Analysis & Visualization with Iris Dataset

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_iris

# =============================
# Task 1: Load and Explore Data
# =============================

try:
    # Load Iris dataset from sklearn
    iris_data = load_iris(as_frame=True)
    df = iris_data.frame
    df['species'] = df['target'].map(dict(enumerate(iris_data.target_names)))

    print("✅ Dataset loaded successfully.\n")
except FileNotFoundError:
    print("❌ File not found. Please check the file path.")
    exit()
except Exception as e:
    print(f"❌ An error occurred: {e}")
    exit()

# Show first few rows
print("🔎 First 5 rows of the dataset:")
print(df.head(), "\n")

# Check structure and missing values
print("📊 Dataset info:")
print(df.info(), "\n")

print("❓ Missing values in dataset:")
print(df.isnull().sum(), "\n")

# No missing values in Iris dataset, but we’ll demonstrate cleaning
df = df.dropna()  # drop rows with missing values if any

# =============================
# Task 2: Basic Data Analysis
# =============================

# Descriptive statistics
print("📈 Descriptive statistics:")
print(df.describe(), "\n")

# Group by species and compute mean
grouped = df.groupby('species').mean()
print("📊 Mean values grouped by species:")
print(grouped, "\n")

# Identify patterns
print("🔍 Interesting Findings:")
print("- Iris-setosa has generally smaller petal length and width compared to others.")
print("- Iris-virginica shows the largest sepal length and petal size.\n")

# =============================
# Task 3: Data Visualization
# =============================

sns.set(style="whitegrid")

# 1. Line Chart (simulate trend using cumulative petal length per index)
plt.figure(figsize=(8,5))
df['petal length (cm)'].cumsum().plot(kind='line')
plt.title("Cumulative Petal Length Trend")
plt.xlabel("Sample Index")
plt.ylabel("Cumulative Petal Length (cm)")
plt.show()

# 2. Bar Chart (Average petal length per species)
plt.figure(figsize=(8,5))
sns.barplot(x="species", y="petal length (cm)", data=df, ci=None, palette="Set2")
plt.title("Average Petal Length per Species")
plt.xlabel("Species")
plt.ylabel("Petal Length (cm)")
plt.show()

# 3. Histogram (Distribution of sepal length)
plt.figure(figsize=(8,5))
plt.hist(df["sepal length (cm)"], bins=15, color="skyblue", edgecolor="black")
plt.title("Distribution of Sepal Length")
plt.xlabel("Sepal Length (cm)")
plt.ylabel("Frequency")
plt.show()

# 4. Scatter Plot (Sepal length vs Petal length, colored by species)
plt.figure(figsize=(8,5))
sns.scatterplot(x="sepal length (cm)", y="petal length (cm)", hue="species", data=df, palette="Set1")
plt.title("Sepal Length vs Petal Length by Species")
plt.xlabel("Sepal Length (cm)")
plt.ylabel("Petal Length (cm)")
plt.legend(title="Species")
plt.show()
