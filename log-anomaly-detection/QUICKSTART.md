# Quick Start Guide

## 🚀 Getting Started in 3 Steps

### Step 1: Setup Environment
```bash
# Clone the repository
git clone https://github.com/yourusername/log-anomaly-detection.git
cd log-anomaly-detection

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Step 2: Generate Sample Logs
```bash
python src/generate_logs.py
```

Expected output:
```
============================================================
Log Anomaly Detection - Synthetic Log Generator
============================================================
Generating 2375 normal logs...
Generating 125 anomalous logs...

✅ Successfully generated 2500 logs
📁 Saved to: data/logs.csv
```

### Step 3: Run Anomaly Detection
```bash
python src/detect_anomalies.py
```

This will:
- Train the Isolation Forest model
- Detect anomalies in the logs
- Generate visualizations
- Create a detailed report

## 📊 Understanding the Output

### 1. Visualizations (output/)
- **anomaly_visualization.png**: Shows detected anomalies across different dimensions
- **feature_importance.png**: Identifies which features are most important for detection
- **confusion_matrix.png**: Shows model performance

### 2. Reports (output/)
- **anomaly_report.csv**: Detailed list of all detected anomalies with severity levels

### 3. Saved Model (models/)
- **isolation_forest_model.pkl**: Trained model that can be reused

## 🔧 Customization

### Adjust Anomaly Detection Sensitivity
Edit `src/detect_anomalies.py`:
```python
detector = LogAnomalyDetector(contamination=0.05)  # 5% expected anomalies
# Change to 0.10 for 10%, or 0.02 for 2%
```

### Generate More Logs
Edit `src/generate_logs.py`:
```python
generator = LogGenerator(num_logs=5000, anomaly_rate=0.05)
# Increase num_logs for larger dataset
```

### Use Your Own Logs
Replace `data/logs.csv` with your own CSV file containing columns:
- timestamp
- source
- event_type
- severity
- user_id
- ip_address
- response_time_ms
- request_size_bytes
- message

## 🎯 What Makes This Project Stand Out

1. **Real-world applicability**: Uses actual SOC techniques
2. **Machine learning**: Implements state-of-the-art Isolation Forest
3. **Comprehensive analysis**: Multiple visualization types
4. **Production-ready**: Modular code, error handling, documentation
5. **Research connection**: Directly relates to AI in cybersecurity

## 📚 Next Steps

1. **Experiment with different algorithms**: Try One-Class SVM, Autoencoder
2. **Add real-time processing**: Implement streaming log analysis
3. **Build a dashboard**: Create a web UI with Flask/Streamlit
4. **Integration**: Connect to actual log sources (syslog, AWS CloudWatch)
5. **Advanced features**: Add alert notifications, automated response

## 🆘 Troubleshooting

**Issue**: Module not found error
```bash
# Make sure you're in the project directory and venv is activated
cd log-anomaly-detection
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
```

**Issue**: No data/logs.csv file
```bash
# Generate the sample logs first
python src/generate_logs.py
```

## 📞 Need Help?

- Check the main README.md for detailed documentation
- Review the code comments in each module
- Open an issue on GitHub
