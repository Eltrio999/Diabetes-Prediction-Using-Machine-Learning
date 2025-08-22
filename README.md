# 🩺 Diabetes Prediction Using Machine Learning  

This project uses **machine learning algorithms** to predict the likelihood of diabetes based on patient data.  
By testing multiple algorithms — KNN, SVC, Decision Tree, Random Forest, and XGBoost — we found that **Random Forest achieved the highest accuracy (99.2%)**.  
The trained model is deployed with **Streamlit**, allowing users to input medical data and receive real-time predictions.  

---

## 📑 Table of Contents
- [Introduction](#introduction)
- [Dataset](#dataset)
- [Methodology](#methodology)
- [Results](#results)
- [Deployment](#deployment)
- [Screenshots](#screenshots)
- [Future Work](#future-work)
- [Contributors](#contributors)

---

## 🔎 Introduction
Diabetes is a major global health challenge, projected to affect more than 592 million people by 2035.  
Early detection can prevent severe complications.  
This project leverages machine learning techniques to build a predictive model that supports early diabetes diagnosis.  
![Flowchart](images/Picture3.jpg)


---

## 📂 Dataset
Two datasets were used:
1. **Sylhet Diabetes Hospital (Bangladesh)** – Symptom-based dataset with male and female patients.  
2. **National Institute of Diabetes and Digestive and Kidney Diseases** – Clinical dataset with medical measurements (e.g., glucose, BMI, insulin).  

---

## 🛠️ Methodology
Algorithms tested:
- **K Nearest Neighbors (KNN)**
- **Support Vector Classifier (SVC)**
- **Decision Tree**
- **Random Forest**
- **XGBoost**

Performance metrics:
- Accuracy  
- Precision  
- Recall  

**Random Forest** consistently delivered the highest accuracy across both datasets.  

---

## 📊 Results
| Algorithm      | Accuracy |
|----------------|----------|
| KNN            | 86%      |
| SVC            | 66%      |
| Decision Tree  | 98%      |
| Random Forest  | **99.2%**|
| XGBoost        | 97%      |

✅ Random Forest was selected for deployment.  

---

## 🌐 Deployment
We deployed the model using **Streamlit**.  
Users can enter values such as glucose, BMI, age, insulin level, etc., and get predictions in real-time.
## Streamlit Web Interface
![Web Interface](images/Picture1.png)

### Prediction Example
![Prediction Result](images/Picture2.png)
Run locally:
```bash
pip install streamlit scikit-learn pandas numpy
streamlit run app.py
