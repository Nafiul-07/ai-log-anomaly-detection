directly into `README.md`.

---

## **AI-Based Log Anomaly Detection System for Cybersecurity**

---

### **Problem**

Modern systems generate a large volume of logs every second.
Manually analyzing these logs is slow and inefficient.

Important attack patterns such as:

* brute-force attacks
* SQL injection
* privilege escalation

can go undetected in real-world environments.

---

### **Solution**

This project implements an **automated anomaly detection system** using machine learning.

The system:

* generates synthetic log data
* processes and extracts features
* applies an **unsupervised ML model (Isolation Forest)**
* detects abnormal behavior in logs
* produces reports and visualizations

---

### **Key Features**

* **Synthetic log generation** with realistic attack patterns
* **Feature extraction** from raw logs
* **Unsupervised anomaly detection (Isolation Forest)**
* **End-to-end pipeline** from data generation to detection
* **Visualization outputs** for analysis

---

### **Technologies Used**

* **Python**
* **NumPy**
* **Pandas**
* **Scikit-learn**
* **Matplotlib**
* **Seaborn**

---

### **System Workflow**

1. Generate synthetic logs
2. Preprocess log data
3. Extract relevant features
4. Train Isolation Forest model
5. Detect anomalies
6. Generate outputs and visualizations

---

### **Results**

The system successfully:

* detected anomalies from simulated attack patterns
* generated structured outputs for analysis

Output files include:

* **anomaly_report.csv**
* **anomaly_visualization.png**
* **confusion_matrix.png**
* **feature_importance.png**

A trained model is also saved as:

* **models/isolation_forest_model.pkl**

---

### **Future Improvements**

* **Real-time log processing** instead of batch processing
* Integration with **SIEM tools (e.g., Splunk, ELK Stack)**
* Use of **deep learning models (LSTM, Autoencoders)**
* Development of an **automated alert or response system**
* Deployment as a **scalable security monitoring service**

---

### **Research Relevance**

This project demonstrates a **foundational approach to anomaly detection in cybersecurity**.

It can be extended into:

* **automated incident response systems**
* **AI-driven security monitoring solutions**

making it relevant for research in **applied machine learning for cybersecurity**.

---
### **How to Run**

1. Clone the repository:
git clone <your-repo-link>

2. Navigate to the project folder:
cd log-anomaly-detection

3. Create virtual environment:
py -3.11 -m venv venv

4. Install dependencies:
.\venv\Scripts\python.exe -m pip install -r requirements.txt

5. Run the system:
.\venv\Scripts\python.exe src/generate_logs.py
.\venv\Scripts\python.exe src/detect_anomalies.py



---

### **Sample Output**

![Anomaly Visualization](output/anomaly_visualization.png)
![Confusion Matrix](output/confusion_matrix.png)
![Feature Importance](output/feature_importance.png)
---

### **Author**

Nafiul Ferdous Aronnya  
Bachelor of Information Technology (Cybersecurity)  
Melbourne, Australia