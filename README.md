# End-to-End Data Science Project

## 📌 Project Overview
This project demonstrates an end-to-end data science workflow starting from data collection and preprocessing to model training and deployment using Flask.  
The application predicts whether a student will PASS or FAIL based on academic parameters.

---

## 🎯 Objective
To build and deploy a machine learning model that predicts student results using:
- Study Hours
- Attendance Percentage
- Previous Exam Score

---

## 🛠️ Technologies Used
- Python 3.10
- Pandas
- NumPy
- Scikit-learn
- Joblib
- Flask
- HTML & CSS

---
---

## 📊 Dataset
The dataset contains student academic information:
- `study_hours`
- `attendance`
- `previous_score`
- `result` (target variable)

---

## ⚙️ Model Training
- Logistic Regression is used for classification.
- The model is trained using scikit-learn.
- The trained model is saved using `joblib` as `model.pkl`.

Run model training:
```bash
python src/model_training.py
