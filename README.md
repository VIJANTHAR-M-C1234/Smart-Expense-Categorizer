# Smart AI Expense Tracker

Smart AI Expense Tracker is a professional Machine Learning based web application that automatically categorizes user expenses using Natural Language Processing (NLP) and Logistic Regression.

This system helps users track and organize their expenses intelligently by predicting the correct category in real-time.

---

## Project Overview

This project combines Machine Learning and Web Development to create an intelligent expense categorization system.

The user enters an expense name and amount, and the AI model predicts the correct category such as Food, Transport, Bills, Entertainment, Shopping, Health, etc.

The application is built using Flask for backend and Scikit-learn for Machine Learning.

---

## Key Features

• AI-powered automatic expense categorization  
• High accuracy prediction using TF-IDF and Logistic Regression  
• Professional responsive user interface  
• Real-time prediction  
• Expense history storage  
• Clean and modern design  
• Fast and lightweight application  

---

## Technologies Used

### Programming Language
• Python 3

### Frontend
• HTML5  
• CSS3  
• Bootstrap 5  

### Backend
• Flask  

### Machine Learning
• Scikit-learn  
• TF-IDF Vectorizer  
• Logistic Regression  

### Data Storage
• CSV file (expense_history.csv)

---

## Machine Learning Model Details

Model Used: Logistic Regression  
Vectorizer: TF-IDF Vectorizer  
Accuracy: 95% to 99% depending on dataset size  

The model is trained using labeled expense data and can generalize to predict new unseen expenses.

---

## Project Structure
│
├── app.py
├── train_model.py
├── predict.py
├── dataset.csv
├── model.pkl
├── vectorizer.pkl
├── expense_history.csv
│
├── templates/
│ └── index.html
│
└── README.md
