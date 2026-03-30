import pandas as pd
from sklearn.tree import DecisionTreeClassifier
import pickle

# Load your dataset
df = pd.read_csv("C:/Users/KIIT/Desktop/titanic/Titanic.csv")

# Select important columns
df = df[['pclass', 'sex', 'age', 'survived']]

# Handle missing values
df['age'].fillna(df['age'].mean(), inplace=True)

# Convert categorical to numeric
df['sex'] = df['sex'].map({'male': 0, 'female': 1})

# Features & target
X = df[['pclass', 'sex', 'age']]
y = df['survived']

# Train model
model = DecisionTreeClassifier()
model.fit(X, y)

# Save model
with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model saved successfully ✅")