from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from flask import send_file
import io
from PIL import Image
from datetime import datetime

from flask import Flask, render_template, request, redirect,session
import sqlite3
import os
from werkzeug.utils import secure_filename

import numpy as np
from PIL import Image
from tensorflow.keras.models import load_model
from tensorflow.keras.applications.efficientnet import preprocess_input

app = Flask(__name__)
app.secret_key = "dermavision_secret_key"

# Load EfficientNet Model
MODEL_PATH = "model/skin_cancer_efficientnet_fixed.h5"

model = load_model(
    MODEL_PATH,
    compile=False,
    safe_mode=False
)

classes = [
    "Actinic Keratosis",
    "Basal Cell Carcinoma",
    "Benign Keratosis",
    "Dermatofibroma",
    "Melanoma",
    "Melanocytic Nevus",
    "Squamous Cell Carcinoma",
    "Vascular Lesion"
]


def predict_skin_cancer(image_path):

    img = Image.open(image_path)

    # convert PNG RGBA to RGB
    img = img.convert("RGB")

    img = img.resize((224,224))

    img = np.array(img)

    img = np.expand_dims(img, axis=0)

    img = preprocess_input(img)

    prediction = model.predict(img)

    index = np.argmax(prediction)

    confidence = np.max(prediction) * 100

    result = classes[index]

    return result, confidence

# Upload Configuration
UPLOAD_FOLDER = "static/uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]

        conn = sqlite3.connect("database/users.db")
        cursor = conn.cursor()

        try:

            cursor.execute("""
            INSERT INTO users(username,email,password)
            VALUES(?,?,?)
            """, (username, email, password))

            conn.commit()

            conn.close()

            return redirect("/login")


        except sqlite3.IntegrityError:

            conn.close()

            return render_template(
                "register.html",
                error="Username or Email already exists!"
            )


    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        conn = sqlite3.connect("database/users.db")
        cursor = conn.cursor()

        cursor.execute("""
        SELECT * FROM users
        WHERE email=? AND password=?
        """, (email, password))

        user = cursor.fetchone()

        conn.close()

        if user:
            return redirect("/dashboard")
        else:
            return "Invalid Email or Password"

    return render_template("login.html")


@app.route("/dashboard")
def dashboard():

    conn = sqlite3.connect("database/users.db")
    cursor = conn.cursor()

    # Total patients
    cursor.execute("SELECT COUNT(*) FROM patients")
    total_patients = cursor.fetchone()[0]


    # Benign count
    cursor.execute("""
        SELECT COUNT(*) FROM patients
        WHERE prediction LIKE '%Benign%'
    """)
    benign_cases = cursor.fetchone()[0]


    # Cancer count
    cursor.execute("""
        SELECT COUNT(*) FROM patients
        WHERE prediction LIKE '%Malignant%'
        OR prediction LIKE '%Melanoma%'
    """)
    cancer_cases = cursor.fetchone()[0]


    conn.close()


    return render_template(
        "dashboard.html",
        total_patients=total_patients,
        benign_cases=benign_cases,
        cancer_cases=cancer_cases
    )

@app.route("/upload", methods=["GET", "POST"])
def upload():

    if request.method == "POST":

        patient_name = request.form["patient_name"]
        age = request.form["age"]
        gender = request.form["gender"]
        notes = request.form["notes"]

        image = request.files["image"]
        patient_photo = request.files["patient_photo"]

        if image and patient_photo:

            # Save Skin Lesion Image
            filename = secure_filename(image.filename)

            filepath = os.path.join(
                app.config["UPLOAD_FOLDER"],
                filename
            )

            image.save(filepath)
            # Save Patient Photo
            photo_filename = secure_filename(patient_photo.filename)

            photo_path = os.path.join(
                app.config["UPLOAD_FOLDER"],
                photo_filename
            )

            patient_photo.save(photo_path)

            # AI Prediction
            result, confidence = predict_skin_cancer(filepath)

            confidence = round(confidence, 2)

            # Risk Assessment
            if confidence < 40:

                risk = "Low Risk"
                risk_color = "success"

                recommendation = (
                    "The lesion appears to have a low probability of being malignant. Continue monitoring and consult a doctor if changes occur."
                )

            elif confidence < 75:

                risk = "Medium Risk"
                risk_color = "warning"

                recommendation = (
                    "Moderate probability detected. A dermatologist consultation is recommended within the next few weeks."
                )

            else:

                risk = "High Risk"
                risk_color = "danger"

                recommendation = (
                    "High probability detected. Please consult a dermatologist as soon as possible for clinical evaluation."
                )

            display_result = f"{result} ({confidence}%)"
            # Create prediction variable
            prediction = display_result

            # Save to Database
            conn = sqlite3.connect("database/users.db")
            cursor = conn.cursor()

            cursor.execute("""
            INSERT INTO patients
            (patient_name, age, gender, notes, image_path, prediction, confidence, analysis_date)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                patient_name,
                age,
                gender,
                notes,
                filepath,
                prediction,
                confidence,
                datetime.now().strftime("%d-%m-%Y %H:%M")
            ))

            conn.commit()
            patient_id = cursor.lastrowid
            conn.close()

            return render_template(
                "result.html",
                id=patient_id,
                patient_name=patient_name,
                age=age,
                gender=gender,
                notes=notes,
                prediction=prediction,
                image=filename,
                patient_photo=photo_filename,
                result=result,
                confidence=confidence,
                risk=risk,
                risk_color=risk_color,
                recommendation=recommendation
            )

    return render_template("upload.html")

@app.route("/patients")
def patients():

    conn = sqlite3.connect("database/users.db")
    conn.row_factory = sqlite3.Row   # allows column name access
    cursor = conn.cursor()

    cursor.execute("""
        SELECT 
            id,
            patient_name,
            age,
            gender,
            notes,
            image_path,
            prediction
        FROM patients
        ORDER BY id DESC
    """)

    records = cursor.fetchall()

    conn.close()

    return render_template(
        "patients.html",
        records=records
    )

@app.route("/patient/<int:id>")
def patient_details(id):

    conn = sqlite3.connect("database/users.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM patients WHERE id=?",
        (id,)
    )

    patient = cursor.fetchone()

    conn.close()

    return render_template(
        "patient_details.html",
        patient=patient
    )

@app.route("/download_report/<int:id>")
def download_report(id):

    conn = sqlite3.connect("database/users.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM patients WHERE id=?",
        (id,)
    )

    patient = cursor.fetchone()

    conn.close()


    if patient is None:
        return "Patient record not found"


    pdf = io.BytesIO()

    c = canvas.Canvas(
        pdf,
        pagesize=letter
    )


    c.setFont("Helvetica-Bold", 18)

    c.drawString(
        180,
        750,
        "DermaVision AI Report"
    )


    c.setFont("Helvetica", 12)


    y = 680


    data = [

        f"Patient Name: {patient[1]}",
        f"Age: {patient[2]}",
        f"Gender: {patient[3]}",
        f"Notes: {patient[4]}",
        f"Prediction: {patient[6]}",
        f"Confidence: {patient[7]} %",
        f"Date: {patient[8]}"

    ]


    for line in data:

        c.drawString(
            100,
            y,
            line
        )

        y -= 30



    image_path = patient[5]


    try:

        c.drawImage(
            image_path,
            100,
            250,
            width=250,
            height=250
        )

    except Exception as e:

        print("Image not added:", e)


    c.save()

    pdf.seek(0)


    return send_file(
        pdf,
        download_name="DermaVision_Report.pdf",
        as_attachment=True
    )

@app.route("/reports")
def reports():

    conn = sqlite3.connect("database/users.db")
    cursor = conn.cursor()


    cursor.execute("SELECT COUNT(*) FROM patients")
    total = cursor.fetchone()[0]


    cursor.execute("""
        SELECT COUNT(*) FROM patients
        WHERE prediction LIKE '%Benign%'
    """)
    benign = cursor.fetchone()[0]


    cursor.execute("""
        SELECT COUNT(*) FROM patients
        WHERE prediction LIKE '%Malignant%'
        OR prediction LIKE '%Melanoma%'
    """)
    risk = cursor.fetchone()[0]


    cursor.execute("""
        SELECT AVG(confidence) FROM patients
    """)
    avg_confidence = cursor.fetchone()[0]

     # confidence check
    try:
        cursor.execute("""
         SELECT AVG(confidence) FROM patients
        """)
        avg_confidence = cursor.fetchone()[0]

    except sqlite3.OperationalError:
     avg_confidence = 0

    conn.close()


    return render_template(
        "reports.html",
        total=total,
        benign=benign,
        risk=risk,
        confidence=round(avg_confidence,2) if avg_confidence else 0
    )

@app.route("/history")
def history():

    conn = sqlite3.connect("database/users.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM patients
        ORDER BY id DESC
    """)

    records = cursor.fetchall()

    conn.close()

    return render_template(
        "history.html",
        records=records
    )

@app.route("/logout")
def logout():

    session.clear()

    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)