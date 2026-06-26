# 🩺 DermaVision AI

An AI-powered web application for skin cancer detection using deep learning.
DermaVision AI analyzes skin lesion images and provides prediction results with confidence score, risk assessment, and downloadable medical reports.

---

## 📌 Project Overview

DermaVision AI is a healthcare-focused AI application developed using Flask and Deep Learning.

The system allows users to register, login, upload patient details, analyze skin lesion images, and generate AI-based reports.

The application uses an EfficientNet deep learning model trained for skin cancer classification.

---

## 🚀 Features

### 👤 User Management

* User Registration
* Secure Login System
* User authentication using SQLite database

### 🧑 Patient Management

* Add patient information
* Store patient details
* Upload patient photograph
* Maintain patient history

### 🤖 AI Skin Cancer Detection

* Upload skin lesion image
* AI-based image analysis
* EfficientNet model prediction
* Confidence score generation

### 📊 Risk Assessment

The system categorizes results into:

* Low Risk
* Medium Risk
* High Risk

and provides medical recommendations.

### 📄 Report Generation

* Generate PDF analysis report
* Include:

  * Patient details
  * Prediction result
  * Confidence score
  * Analysis date
  * Uploaded image

---

## 🛠️ Technologies Used

### Frontend

* HTML5
* CSS3
* Bootstrap 5

### Backend

* Python
* Flask

### AI / Machine Learning

* TensorFlow
* Keras
* EfficientNet

### Database

* SQLite

### Libraries

* NumPy
* Pillow
* Werkzeug
* ReportLab

---

## 📂 Project Structure

```
DermaVision_AI/

│── app.py
│── README.md
│── requirements.txt
│
│── database/
│ ├── users.db
│ ├── final_recovered.db
│ ├── fixed_users.db
│ ├── recovered.db
│ └── backup databases
│
│── model/
│ ├── skin_cancer_efficientnet.h5
│ ├── skin_cancer_efficientnet_fixed.h5
│ ├── skin_model.h5
│ └── predict.py
│
│── static/
│ │
│ ├── css/
│ │ └── style.css
│ │
│ ├── uploads/
│ │ └── uploaded images
│ │
│ └── reports/
│
│── uploads/
│ └── patient uploaded images
│
│── templates/
│ ├── base.html
│ ├── dashboard.html
│ ├── history.html
│ ├── home.html
│ ├── login.html
│ ├── patients.html
│ ├── patient_details.html
│ ├── register.html
│ ├── reports.html
│ ├── result.html
│ └── upload.html
│
│── utils/
│ └── database.py
│
│── venv/
│
│── create_patients_table.py
│── check_patients_table.py
│── add_confidence_column.py
│── add_date_column.py
│── fix_model.py
│── recover_db.py
│── recovered.sql
│── sqlite3.exe

```

---

## ⚙️ Installation

Clone or download the project.
git clone https://github.com/bandarusahasra96-taju/DermaVision_AI.git

Install required packages:

```
pip install -r requirements.txt
```

---

## ▶️ Running the Application

Activate virtual environment:

Windows:

```
venv\Scripts\activate
```

Run Flask:

```
python app.py
```

Open browser:

```
http://127.0.0.1:5000
```

---

## 🧠 AI Model

The project uses EfficientNet architecture for image classification.

Workflow:

```
Skin Image
      ↓
Image Preprocessing
      ↓
EfficientNet Model
      ↓
Prediction
      ↓
Confidence Score
      ↓
Risk Assessment
      ↓
PDF Report
```

---

## ⚠️ Disclaimer

This application is developed for educational purposes only.

AI predictions should not replace professional medical diagnosis.

Always consult a qualified dermatologist for clinical decisions.

---

## 👩‍💻 Author

DermaVision AI Project
