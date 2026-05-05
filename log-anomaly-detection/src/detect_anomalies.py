"""
Anomaly Detection Script
Main script for training and evaluating the Isolation Forest model
"""

import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.metrics import classification_report, confusion_matrix, precision_score, recall_score, f1_score
import joblib
import warnings
warnings.filterwarnings('ignore')

# Import custom modules
from preprocessing import LogPreprocessor
from visualize import AnomalyVisualizer

class LogAnomalyDetector:
    def __init__(self, contamination=0.05, random_state=42):
        """
        Initialize the anomaly detector
        
        Args:
            contamination: Expected proportion of anomalies (0.05 = 5%)
            random_state: Random seed for reproducibility
        """
        self.contamination = contamination
        self.random_state = random_state
        self.model = None
        self.preprocessor = LogPreprocessor()
        self.visualizer = AnomalyVisualizer()
        
    def load_data(self, filepath='data/logs.csv'):
        """Load log data from CSV"""
        print("="*70)
        print("LOADING LOG DATA")
        print("="*70)
        
        df = pd.read_csv(filepath)
        print(f"\n✅ Loaded {len(df)} log entries from {filepath}")
        print(f"\nDataset shape: {df.shape}")
        print(f"\nColumns: {list(df.columns)}")
        
        return df
    
    def train_model(self, X):
        """Train the Isolation Forest model"""
        print("\n" + "="*70)
        print("TRAINING ISOLATION FOREST MODEL")
        print("="*70)
        
        self.model = IsolationForest(
            contamination=self.contamination,
            random_state=self.random_state,
            n_estimators=100,
            max_samples='auto',
            max_features=1.0,
            bootstrap=False,
            n_jobs=-1,
            verbose=0
        )
        
        print(f"\nModel parameters:")
        print(f"  • Algorithm: Isolation Forest")
        print(f"  • Contamination rate: {self.contamination*100}%")
        print(f"  • Number of estimators: 100")
        print(f"  • Random state: {self.random_state}")
        
        print(f"\n🔄 Training model on {X.shape[0]} samples with {X.shape[1]} features...")
        self.model.fit(X)
        print("✅ Model training completed!")
        
    def predict_anomalies(self, X):
        """Predict anomalies in the data"""
        print("\n" + "="*70)
        print("DETECTING ANOMALIES")
        print("="*70)
        
        # Predict: -1 for anomalies, 1 for normal
        predictions = self.model.predict(X)
        
        # Convert to binary: 1 for anomaly, 0 for normal
        predictions_binary = np.where(predictions == -1, 1, 0)
        
        # Get anomaly scores
        scores = self.model.score_samples(X)
        
        print(f"\n✅ Anomaly detection completed!")
        print(f"  • Total samples: {len(predictions_binary)}")
        print(f"  • Detected anomalies: {predictions_binary.sum()}")
        print(f"  • Detection rate: {(predictions_binary.sum()/len(predictions_binary))*100:.2f}%")
        
        return predictions_binary, scores
    
    def evaluate_model(self, y_true, y_pred):
        """Evaluate model performance"""
        print("\n" + "="*70)
        print("MODEL EVALUATION")
        print("="*70)
        
        # Calculate metrics
        precision = precision_score(y_true, y_pred)
        recall = recall_score(y_true, y_pred)
        f1 = f1_score(y_true, y_pred)
        
        print(f"\n📊 Performance Metrics:")
        print(f"  • Precision: {precision:.4f}")
        print(f"  • Recall: {recall:.4f}")
        print(f"  • F1-Score: {f1:.4f}")
        
        print(f"\n📋 Detailed Classification Report:")
        print(classification_report(y_true, y_pred, target_names=['Normal', 'Anomaly']))
        
        print(f"\n🔢 Confusion Matrix:")
        cm = confusion_matrix(y_true, y_pred)
        print(f"                Predicted")
        print(f"                Normal  Anomaly")
        print(f"Actual Normal   {cm[0][0]:6d}  {cm[0][1]:6d}")
        print(f"       Anomaly  {cm[1][0]:6d}  {cm[1][1]:6d}")
        
        return {
            'precision': precision,
            'recall': recall,
            'f1_score': f1,
            'confusion_matrix': cm
        }
    
    def calculate_feature_importance(self, X, feature_names):
        """Calculate feature importance based on anomaly scores"""
        print("\n🔍 Calculating feature importance...")
        
        # Use permutation-based importance approximation
        baseline_scores = self.model.score_samples(X)
        importance_scores = np.zeros(X.shape[1])
        
        for i in range(X.shape[1]):
            X_permuted = X.copy()
            np.random.shuffle(X_permuted[:, i])
            permuted_scores = self.model.score_samples(X_permuted)
            importance_scores[i] = np.abs(baseline_scores - permuted_scores).mean()
        
        # Normalize
        importance_scores = importance_scores / importance_scores.sum()
        
        return importance_scores
    
    def save_model(self, filepath='models/isolation_forest_model.pkl'):
        """Save the trained model"""
        joblib.dump(self.model, filepath)
        print(f"\n💾 Model saved to: {filepath}")
    
    def save_results(self, df, predictions, scores, output_path='output/anomaly_report.csv'):
        """Save detection results to CSV"""
        results_df = df.copy()
        results_df['predicted_anomaly'] = predictions
        results_df['anomaly_score'] = scores
        
        # Classify severity based on score
        def classify_severity(row):
            if row['predicted_anomaly'] == 0:
                return 'NORMAL'
            elif row['anomaly_score'] < -0.5:
                return 'HIGH'
            elif row['anomaly_score'] < -0.2:
                return 'MEDIUM'
            else:
                return 'LOW'
        
        results_df['anomaly_severity'] = results_df.apply(classify_severity, axis=1)
        
        # Save only anomalies for the report
        anomalies_df = results_df[results_df['predicted_anomaly'] == 1].copy()
        anomalies_df = anomalies_df.sort_values('anomaly_score')
        
        anomalies_df.to_csv(output_path, index=False)
        print(f"📄 Anomaly report saved to: {output_path}")
        
        return results_df

def main():
    """Main execution function"""
    print("\n" + "="*70)
    print("AI-BASED LOG ANOMALY DETECTION SYSTEM")
    print("="*70)
    
    # Initialize detector
    detector = LogAnomalyDetector(contamination=0.05, random_state=42)
    
    # Load data
    df = detector.load_data('data/logs.csv')
    
    # Prepare features
    X, df_processed = detector.preprocessor.prepare_features(df, fit=True)
    feature_names = detector.preprocessor.get_feature_names()
    
    # Train model
    detector.train_model(X)
    
    # Predict anomalies
    predictions, scores = detector.predict_anomalies(X)
    
    # Evaluate (if we have ground truth labels)
    if 'is_anomaly' in df.columns:
        y_true = df['is_anomaly'].values
        metrics = detector.evaluate_model(y_true, predictions)
        
        # Plot confusion matrix
        detector.visualizer.plot_confusion_matrix(y_true, predictions)
    
    # Calculate feature importance
    feature_importance = detector.calculate_feature_importance(X, feature_names)
    
    # Create visualizations
    detector.visualizer.plot_anomaly_detection(df_processed, predictions)
    detector.visualizer.plot_feature_importance(feature_importance, feature_names)
    detector.visualizer.print_detection_summary(df_processed, predictions)
    
    # Save results
    results_df = detector.save_results(df_processed, predictions, scores)
    
    # Save model
    detector.save_model()
    
    print("\n" + "="*70)
    print("✅ ANOMALY DETECTION COMPLETE!")
    print("="*70)
    print("\n📁 Output files generated:")
    print("  • output/anomaly_visualization.png")
    print("  • output/feature_importance.png")
    print("  • output/confusion_matrix.png")
    print("  • output/anomaly_report.csv")
    print("  • models/isolation_forest_model.pkl")
    print("\n" + "="*70 + "\n")

if __name__ == "__main__":
    main()
