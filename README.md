# 📊 Insurance Charges Data Analysis

This project focuses on **exploratory data analysis (EDA)** of an insurance dataset to understand the factors affecting medical insurance charges. The analysis is structured step-by-step, making it beginner-friendly and portfolio-ready.

---

## 📁 Dataset Overview

The dataset contains information about individuals and their medical insurance charges. It includes both **numerical** and **categorical** features such as age, BMI, smoking status, and region.

**Target Variable:** `charges` – represents the medical insurance cost.

---

## 🧩 Section 01: Data Acquisition & Setup

In this step, we:

* Imported essential Python libraries (`NumPy`, `Pandas`, `Matplotlib`, `Seaborn`)
* Loaded the dataset using `pandas.read_csv()`
* Displayed the first few rows to understand the structure of the data

This step ensures the dataset is properly loaded and ready for analysis.

---

## 🔍 Section 02: Dataset Exploration

Here, we performed an initial exploration of the dataset:

* Checked dataset dimensions using `df.shape`
* Inspected data types of each column
* Generated descriptive statistics using `df.describe()`

This helps in understanding data distribution, ranges, and basic statistics.

---

## 🧠 Section 03: Feature Identification

Features were categorized into:

* **Numerical Features**: Integer and float columns (e.g., age, BMI, charges)
* **Categorical Features**: Object/string columns (e.g., sex, smoker, region)

We also counted the total number of numerical and categorical features, which is essential for further preprocessing and modeling.

---

## 🎯 Section 04: Target Variable Analysis

The target variable `charges` was analyzed in detail:

* Plotted its distribution using a histogram
* Observed right-skewness in the data
* Applied **log transformation** (`log1p`) to normalize the distribution

This step improves data understanding and prepares it for machine learning models.

---

## 🧹 Section 05: Missing Values Analysis

We checked for missing values using:

```python
df.isnull().sum()
```

Result:

* ✅ No missing values were found in the dataset

This confirms the dataset is clean and does not require imputation.

---

## 📦 Section 06: Outlier Detection & Visualization

### 🔹 Box Plots

* Box plots were created for all numerical features
* This helped identify outliers, especially in `charges`

### 🔹 Feature vs Target Analysis

* Scatter plots were used to analyze relationships between:

  * **BMI vs Charges**
  * **Age vs Charges**

**Observations:**

* BMI shows a weak positive correlation with charges
* Age shows a moderate positive relationship
* High charges are often associated with smokers (visible as outliers)

---

## 📌 Key Insights

* Insurance charges are highly skewed
* Log transformation improves distribution
* Age and BMI influence charges, but smoking status plays a major role
* Dataset is clean and well-structured

---

## 🛠️ Tools & Libraries Used

* Python
* NumPy
* Pandas
* Matplotlib
* Seaborn

---

## 🚀 Future Scope

* Feature encoding (categorical variables)
* Building regression models
* Predicting insurance charges
* API integration using FastAPI

---

✨ This project is a strong foundation for **Data Analysis, Data Science, and ML workflows**, and is ideal for showcasing on GitHub or in a portfolio.
