# Phishing Website Detection Using Machine Learning

## Overview

This project explores phishing website detection using supervised machine learning models. Multiple classifiers were trained and evaluated using cybersecurity-related website and URL features extracted from legitimate and phishing websites.

The project includes:

* Exploratory Data Analysis (EDA)
* Data preprocessing and feature scaling
* Machine learning model training
* Model evaluation and comparison
* Feature importance analysis
* Visualization of phishing-related patterns

---

## Models Used

* Logistic Regression
* Decision Tree
* Random Forest

---

## Dataset

The dataset contains phishing and legitimate website samples with 89 extracted features related to:

* URL structure
* Domain information
* Hyperlink behavior
* Website reputation
* Web traffic
* Security indicators

Dataset Size:

* Training Samples: 7658
* Testing Samples: 3772

---

## Results

| Model               | Accuracy |
| ------------------- | -------- |
| Logistic Regression | 94.27%   |
| Decision Tree       | 93.16%   |
| Random Forest       | 96.21%   |

Random Forest achieved the strongest overall performance.

---

## Repository Structure

```bash
breach_analyzer/
│
├── data/
├── notebooks/
├── visuals/
├── report/
├── README.md
├── requirements.txt
└── .gitignore
```

---

## Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Matplotlib
* Seaborn
* Jupyter Notebook

---

## Author

Mounika Mukkapati
Rutgers University
Spring 2026
