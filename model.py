import pandas as pd
from sklearn.linear_model import LogisticRegression
import pickle

# Load CSV file
df = pd.read_csv("students.csv")  


X = df[["Study_Hours", "Attendance"]]  
y = df["Result"]                        

# Train the model
model = LogisticRegression()
model.fit(X, y)


pickle.dump(model, open("model.pkl", "wb"))

print("Model trained and saved successfully!")
