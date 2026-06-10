# Student Performance Prediction Using Machine Learning

## Overview

This project predicts student academic performance based on factors such as weekly self-study hours, attendance percentage, and class participation. Multiple machine learning models were trained and evaluated to identify the best-performing algorithm. The final model was deployed as an interactive Streamlit web application for real-time predictions.

---

## Features

* Data preprocessing and analysis
* Model training using:

  * Linear Regression
  * Decision Tree Regressor
  * Random Forest Regressor
* Model evaluation using R² Score and Mean Absolute Error (MAE)
* Feature Importance Analysis
* Model persistence using Pickle (.pkl)
* Interactive Streamlit web application for predictions

---

## Dataset

The dataset contains 1,000,000 student records with the following features:

| Feature                 | Description                           |
| ----------------------- | ------------------------------------- |
| weekly_self_study_hours | Hours spent studying per week         |
| attendance_percentage   | Student attendance percentage         |
| class_participation     | Participation score in class          |
| total_score             | Final student score (Target Variable) |

---

## Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Matplotlib
* Streamlit
* Pickle

---

## Machine Learning Workflow

1. Load and preprocess the dataset
2. Split data into training and testing sets
3. Train multiple regression models
4. Evaluate models using R² Score and MAE
5. Select the best-performing model
6. Analyse feature importance
7. Save trained model using Pickle
8. Deploy model using Streamlit

---

## Model Performance

| Model                   | R² Score | MAE   |
| ----------------------- | -------- | ----- |
| Decision Tree Regressor | 0.716    | 6.113 |
| Linear Regression       | 0.660    | 7.161 |
| Random Forest Regressor | 0.653    | 6.701 |

### Best Model

**Decision Tree Regressor**

* R² Score: 0.716
* MAE: 6.113

---

## Feature Importance

The analysis showed that:

1. Weekly Self-Study Hours – Most Important Feature
2. Attendance Percentage
3. Class Participation

Weekly self-study hours contributed nearly 99.8% of the model's predictive capability.

---

## Streamlit Application

The trained model was deployed using Streamlit, allowing users to:

* Enter study hours
* Enter attendance percentage
* Enter class participation score
* Receive an instant predicted score

---

## Project Structure

Student-Performance-Prediction/

├── app.py

├── student_score_model.pkl

├── student_performance.csv

├── model_comparison.csv

├── screenshots/

└── README.md

---

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/Student-Performance-Prediction.git
cd Student-Performance-Prediction
```

Install dependencies:

```bash
pip install pandas numpy scikit-learn matplotlib streamlit
```

Run the application:

```bash
python -m streamlit run app.py
```

---

## Sample Prediction

Input:

* Weekly Self-Study Hours: 16
* Attendance Percentage: 87
* Class Participation: 7

Output:

Predicted Score: 89.17

---

## Future Enhancements

* Hyperparameter tuning
* Cross-validation
* Additional student performance features
* Cloud deployment using Streamlit Community Cloud
* Performance dashboard with visual analytics

---

## Author

Sri Ramkanna

AI & Data Science Student

Passionate about Machine Learning, Data Science, and AI-driven solutions.
