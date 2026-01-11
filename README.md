
# 🏠 House Price Prediction App

This project is part of my **Machine Learning Internship Task (Task 6)**.  
The objective is to predict house prices based on property features such as size, number of bedrooms, bathrooms, and location using a regression model.

---

##  Objective

- Predict house prices using real estate features
- Apply regression modeling techniques
- Build an interactive web application for manual user input
- Evaluate model performance using MAE and RMSE

---

## 📊 Dataset

- **Source:** Kaggle – House Price Prediction Dataset  
- **Files Used:**
  - `data.csv` → Training data
  - `output.csv` → Test data

---

## ⚙️ Features Used

Numerical Features:
- Bedrooms
- Bathrooms
- Living Area (sqft)
- Lot Area (sqft)
- Floors
- Sqft Above
- Year Built

Categorical Features:
- City
- State Zip
- Country

---

## 🧠 Model Used

- **Linear Regression**
- Feature scaling using **StandardScaler**
- Categorical features handled using **One-Hot Encoding**

---

## 📈 Model Evaluation

The model was evaluated using:
- **Mean Absolute Error (MAE)**
- **Root Mean Squared Error (RMSE)**

Additionally, a comparison between **Actual vs Predicted Prices** was visualized during training.

---

## 🖥️ Web Application (Streamlit)

An interactive Streamlit app (`app.py`) is built where:
- Users manually enter house details
- Click on **Predict**
- Instantly receive the predicted house price

---

## 🚀 How to Run the App

### 1️⃣ Install Required Libraries
```bash
pip install streamlit pandas numpy scikit-learn
