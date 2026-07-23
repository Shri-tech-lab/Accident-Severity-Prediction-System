# 🚗 AI-Driven Real-Time Traffic Accident Severity Detection and Intelligent Emergency Response System Using YOLO-Based Deep Learning

## 📌 Overview

The **AI-Driven Real-Time Traffic Accident Severity Detection and Intelligent Emergency Response System** is a computer vision-based solution designed to detect road accidents in real time and predict their severity using deep learning and machine learning techniques. The system uses **YOLO** for accident detection from video streams and machine learning models to classify the severity of detected accidents. It aims to reduce emergency response time by automatically notifying emergency services with the accident location and severity.

---

## ✨ Features

* Real-time accident detection from video streams using **YOLO**
* Accident severity prediction (Low, Medium, High)
* Intelligent emergency alert generation
* Automatic notification to emergency services
* Real-time monitoring dashboard
* High-speed object detection suitable for surveillance cameras
* Performance comparison of multiple machine learning algorithms

---

## 🛠️ Technologies Used

### Frontend

* HTML5
* CSS3
* JavaScript

### Backend

* Python
* Flask

### Deep Learning

* YOLO (You Only Look Once)

### Machine Learning

* Random Forest
* XGBoost
* LightGBM
* Logistic Regression

### Libraries

* OpenCV
* NumPy
* Pandas
* Scikit-learn
* Ultralytics YOLO
* Matplotlib

---

## 🏗️ System Architecture

```
Traffic Camera / Video Input
            │
            ▼
      YOLO Object Detection
            │
            ▼
 Accident Detection & Feature Extraction
            │
            ▼
 Machine Learning Model
(Random Forest / XGBoost / LightGBM / Logistic Regression)
            │
            ▼
 Severity Prediction
(Low / Medium / High)
            │
            ▼
 Emergency Alert Generation
            │
            ▼
 Ambulance / Police / Hospital Notification
```

---

## 📂 Project Structure

```
Accident-Severity-System/
│
├── dataset/
├── models/
│   ├── yolo_model.pt
│   ├── random_forest.pkl
│   ├── xgboost.pkl
│   ├── lightgbm.pkl
│   └── logistic_regression.pkl
│
├── static/
│
├── templates/
│
├── app.py
├── detect.py
├── severity_prediction.py
├── requirements.txt
├── README.md
└── LICENSE
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/accident-severity-system.git
cd accident-severity-system
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Environment

Windows

```bash
venv\Scripts\activate
```

Linux/macOS

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

---

## 📊 Machine Learning Models

| Model               | Purpose                                        |
| ------------------- | ---------------------------------------------- |
| Logistic Regression | Baseline classification model                  |
| Random Forest       | Ensemble learning using bagging                |
| XGBoost             | Gradient boosting for high prediction accuracy |
| LightGBM            | Fast gradient boosting for large datasets      |

---

## 🚀 Workflow

1. Capture live video from traffic camera.
2. Detect vehicles and accidents using YOLO.
3. Extract relevant accident features.
4. Predict accident severity using trained ML models.
5. Generate emergency alerts.
6. Notify emergency responders for faster assistance.

---

## 📈 Advantages

* Real-time accident detection
* Faster emergency response
* Reduced response delay during the golden hour
* Improved traffic management
* Supports smart city infrastructure
* Helps identify accident-prone locations
* Scalable for surveillance systems

---

## 🔮 Future Enhancements

* GPS-based accident location tracking
* SMS and email notifications
* Integration with Google Maps
* Cloud deployment
* Mobile application
* Driver drowsiness detection
* Automatic ambulance route optimization

---

## 👨‍💻 Author

**Shrinithi S**

* BE Computer Science and Engineering
* Passionate about Artificial Intelligence, Computer Vision, and Cybersecurity

---

## 📜 License

This project is licensed under the **MIT License**.

---

## ⭐ Acknowledgements

* Ultralytics YOLO
* OpenCV
* Scikit-learn
* XGBoost
* LightGBM
* Flask
* Python Community

---

## 📌 Project Objective

The objective of this project is to develop an intelligent road safety system that detects traffic accidents in real time, predicts accident severity using machine learning algorithms, and supports rapid emergency response. By combining YOLO-based object detection with advanced classification models, the system aims to improve road safety, reduce emergency response time, and assist authorities in making informed decisions.
