# Student Marks Predictor 🎓

A beginner-friendly Machine Learning project designed to explore the fundamentals of supervised learning by predicting students' academic performance based on their study habits, attendance, previous academic records, and other factors.

This project represents my initial hands-on experience with building an end-to-end ML application, from data preprocessing and model training to API development and frontend integration.

## 🚀 Project Overview

The Student Marks Predictor takes student-related information as input and uses a trained Machine Learning model to predict their expected examination marks (out of 100).

Users can enter their information through a simple web interface and receive predictions through a FastAPI backend.

## ✨ Features

- Student information input through an HTML form.
- Data validation using Pydantic.
- Categorical feature mapping and numerical input handling.
- Machine Learning model training using Scikit-learn.
- Model serialization and loading using Joblib.
- REST API development using FastAPI.
- Frontend and backend integration using JavaScript Fetch API.
- Prediction results displayed through a simple web interface.

## 📊 Input Features

The model uses the following student-related features:

| Feature | Description |
|---|---|
| Study Hours | Daily study hours |
| Attendance | Attendance percentage |
| Previous Exam Marks | Previous examination performance |
| Assignment Completion | Assignment completion percentage |
| Sleep Hours | Daily sleeping hours |
| Class Participation | Low, Medium, or High |
| Internet Access | Yes or No |
| Extracurricular Hours | Weekly extracurricular activity hours |

## 🛠️ Tech Stack

**Programming Language**
- Python

**Machine Learning**
- Scikit-learn
- Pandas
- NumPy
- Joblib

**Backend**
- FastAPI
- Pydantic

**Frontend**
- HTML
- CSS
- JavaScript

**Development Tools**
- Jupyter Notebook
- VS Code
- Git & GitHub

## 📁 Project Structure

```text
STUDENT_MARKS/
│
├── main.py
├── schema.py
├── index.html
├── preprocessing.ipynb
├── student_marks_training_data.csv
├── best_student_model.pkl
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/marks-predictor.git
```

### 2. Navigate to the project directory

```bash
cd marks-predictor
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/macOS:**
```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the FastAPI application

```bash
uvicorn main:app --reload
```

### 6. Access the application

- Web Interface: http://127.0.0.1:8000/
- API Documentation: http://127.0.0.1:8000/docs

## 🔄 Application Workflow

1. Student enters academic and lifestyle information through the frontend.
2. JavaScript sends the information to the FastAPI backend in JSON format.
3. Pydantic validates the incoming data.
4. Categorical values are mapped into numerical representations.
5. The trained ML model processes the input and generates a prediction.
6. FastAPI returns the predicted marks.
7. JavaScript displays the prediction on the webpage.

## 🎯 Learning Objectives

This project helped me explore and practice:

- Understanding the basic Machine Learning workflow.
- Working with structured datasets using Pandas.
- Data preprocessing and feature handling.
- Training and saving ML models.
- Loading trained models for inference using Joblib.
- Building REST APIs using FastAPI.
- Request validation using Pydantic.
- Integrating a Machine Learning model with a web application.
- Understanding the interaction between frontend, backend, and ML components.

## 🚧 Future Improvements

- Experiment with different regression algorithms.
- Compare model performance using appropriate evaluation metrics.
- Improve feature engineering and preprocessing.
- Add visualizations for student performance.
- Store student records and predictions using PostgreSQL.
- Implement model evaluation and prediction history.

## 📌 Note

This is an educational project developed to understand the fundamentals of Machine Learning and its integration with web development.

Predictions are model-generated estimates and should not be considered actual academic results.

---

**Built as part of my journey into Machine Learning and Full-Stack Development.**