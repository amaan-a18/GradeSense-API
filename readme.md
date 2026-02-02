# 🎓 GradeSense — Student Result Prediction API (FastAPI + Machine Learning)
![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Framework-green)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Scikit--Learn-orange)
![License](https://img.shields.io/badge/License-MIT-brightgreen)
![Status](https://img.shields.io/badge/Status-Active-success)

**GradeSense** is a FastAPI-based Machine Learning REST API that predicts whether a student will **Pass or Fail** based on:

- Study Hours  
- Attendance Percentage  

The trained ML model is loaded from a `model.pkl` file and served through HTTP endpoints.

---

## 🚀 Features

- FastAPI backend  
- RESTful API  
- Swagger UI for easy testing  
- Pre-trained ML model integration  
- Real-time prediction  
- JSON input/output support  

---

## 📁 Project Structure
```bash
GradeSense-API/
│
├── main.py # FastAPI application
├── model.pkl # Trained ML model
├── model.py # Model training script
├── students.csv # Dataset
└── README.md # Project documentation
```

---

## ⚙ Requirements

Make sure Python is installed (Python 3.8+ recommended).

Install required packages:
```bash
pip install fastapi uvicorn pandas numpy scikit-learn
```


---

## ▶ How To Run GradeSense

### Step 1: Open Terminal in Project Folder

Navigate to the folder where `main.py` is located.

---

### Step 2: Start FastAPI Server

Run:
```bash
uvicorn main:app --reload
```

---

### Step 3: Server Started Successfully

You should see:
```bash
Uvicorn running on http://127.0.0.1:8000
```

---

## 🌐 API Endpoints



### ✅ Home Endpoint

**GET /**

Open in browser:
`http://127.0.0.1:8000`

Response:

```json
{
  "message": "Student Result Prediction API is running"
}
```
---
### ✅ Prediction Endpoint

**POST /predict**

URL: `http://127.0.0.1:8000/predict`

---

## 🧪 Testing Using Swagger UI
FastAPI provides built-in interactive API documentation.

Open in browser: `http://127.0.0.1:8000/docs`
Steps:
- Click POST /predict
- Click Try it out
- Enter input
- Click Execute
---
## 🛠 Technologies Used

- Python
- FastAPI
- Uvicorn
- Scikit-learn
- Pandas
- Pickle
---
## 📌 Important Notes

- Keep model.pkl in the same directory as main.py
- Server must be running before sending API requests
- Input values must be numeric
- Do not close the terminal while the server is running
---

## 🚀 Future Improvements

- Add prediction confidence score
- Deploy GradeSense on cloud platforms (Render, Railway, AWS)
- Create frontend dashboard
- Add authentication system
- Improve input validation
---
## 👨‍💻 About GradeSense

GradeSense is designed to help analyze student performance using Machine Learning and modern API technologies.
This project is ideal for educational use, portfolio demonstration, and ML API practice.

---