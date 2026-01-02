# Section 01: Data Acquisition and Setup
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset into a pandas DataFrame
df = pd.read_csv('insurance.csv')
print(df.head())

# SECTION 02: Dataset Exploration
print(df.shape)

print(df.dtypes)

print(df.describe())

# # SECTION 03: Feature Identification

# Identify numerical & categorical features in the dataset
numerical_cols = df.select_dtypes(include=['int64' , 'float64']).columns
categorical_cols = df.select_dtypes(include=['object']).columns
print('Numerical Features : ' , numerical_cols)
print('Categorical features : ' , categorical_cols)

# Print the number of numerical & categorical features 
print('Number of Numerical features : ' , len(numerical_cols))
print('Number of Categorical features : ' , len(categorical_cols))

# SECTION 04: Target Variable Analysis
print(df.columns)

# Identify the target variable in the dataset
target = 'charges'
print("Target Variable:", target)

# Plot the distribution of the target variable using a histogram
plt.figure(figsize=(8,5))
sns.histplot(df['charges'], bins=30, kde=True, color='purple')
plt.title('Distribution of target variable (Charges)')
plt.xlabel('Charges')
plt.ylabel('Frequency')
plt.show()

# apply an appropriate log transformation
sns.histplot(np.log1p(df['charges']), bins=30, kde=True, color='orange')
plt.title('Log Transformed Distribution of Charges')
plt.xlabel('Log(Charges)')
plt.ylabel('Frequency')
plt.show()


# SECTION 05: Missing Values Analysis and Handling
df.isnull().sum()

# SECTION 6: Outlier Detection and Visualization

# Visualize numerical columns using box plots and determine which features contain outliers
plt.figure(figsize=(15, 6))
for i, col in enumerate(numerical_cols):
    plt.subplot(1, len(numerical_cols), i+1)
    sns.boxplot(y=df[col])
    plt.title(col)
plt.tight_layout()
plt.show()

# Plot the relationship between the target variable and selected numerical features (BMI and Age) using appropriate plots.
target = 'charges'
selected_features = ['bmi', 'age']

for feature in selected_features:
    plt.figure()
    sns.scatterplot(x=df[feature], y=df[target])
    plt.title(f'{feature} vs {target}')
    plt.show()
    
# BMI vs Charges: Direct relationship (small positive correlation: 0.198)
# Age vs Charges: Mostly direct relationship (moderate positive correlation: 0.299, scattered due to outliers like smokers)