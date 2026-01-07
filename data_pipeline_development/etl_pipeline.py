import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer

# -------- EXTRACT --------
print("Extracting data...")
data = pd.read_csv("data.csv", engine="python", encoding="latin1")
print("Data extracted successfully\n")

# -------- TRANSFORM --------
print("Transforming data...")

numeric_features = ["age", "salary"]
categorical_features = ["gender"]

numeric_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="mean")),
    ("scaler", StandardScaler())
])

categorical_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder())
])

preprocessor = ColumnTransformer([
    ("num", numeric_pipeline, numeric_features),
    ("cat", categorical_pipeline, categorical_features)
])

processed_data = preprocessor.fit_transform(data)

print("Data transformed successfully\n")

# -------- LOAD --------
print("ETL Process completed successfully!")


data = pd.read_csv("data.csv", engine="python", encoding="latin1")
numeric_features = ["age", "salary"]
categorical_features = ["gender"]
numeric_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="mean")),
    ("scaler", StandardScaler())
])
categorical_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder())
])
preprocessor = ColumnTransformer([
    ("num", numeric_pipeline, numeric_features),
    ("cat", categorical_pipeline, categorical_features)
])
processed_data = preprocessor.fit_transform(data)
final_data = pd.DataFrame(processed_data)
final_data.to_csv("final_data.csv", index=False)

print("Data transformed successfully")
print("ETL Process completed successfully!")
