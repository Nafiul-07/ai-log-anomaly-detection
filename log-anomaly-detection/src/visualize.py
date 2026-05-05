"""
Visualization Module
Creates plots and charts for anomaly detection results
"""

import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import pandas as pd

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

class AnomalyVisualizer:
    def __init__(self):
        self.colors = {
            'normal': '#2ecc71',
            'anomaly': '#e74c3c',
            'background': '#ecf0f1'
        }
    
    def plot_anomaly_detection(self, df, predictions, output_path='output/anomaly_visualization.png'):
        """Plot anomaly detection results"""
        fig, axes = plt.subplots(2, 2, figsize=(16, 12))
        
        # Add predictions to dataframe
        df_plot = df.copy()
        df_plot['predicted_anomaly'] = predictions
        
        # 1. Anomalies over time
        ax1 = axes[0, 0]
        normal_data = df_plot[df_plot['predicted_anomaly'] == 0]
        anomaly_data = df_plot[df_plot['predicted_anomaly'] == 1]
        
        ax1.scatter(normal_data.index, normal_data['response_time_ms'], 
                   c=self.colors['normal'], label='Normal', alpha=0.6, s=30)
        ax1.scatter(anomaly_data.index, anomaly_data['response_time_ms'], 
                   c=self.colors['anomaly'], label='Anomaly', alpha=0.8, s=50, marker='x')
        ax1.set_xlabel('Log Entry Index', fontsize=12)
        ax1.set_ylabel('Response Time (ms)', fontsize=12)
        ax1.set_title('Anomaly Detection: Response Time Pattern', fontsize=14, fontweight='bold')
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
        # 2. Severity distribution
        ax2 = axes[0, 1]
        severity_counts = df_plot.groupby(['severity', 'predicted_anomaly']).size().unstack(fill_value=0)
        severity_counts.plot(kind='bar', ax=ax2, color=[self.colors['normal'], self.colors['anomaly']])
        ax2.set_xlabel('Severity Level', fontsize=12)
        ax2.set_ylabel('Count', fontsize=12)
        ax2.set_title('Anomalies by Severity Level', fontsize=14, fontweight='bold')
        ax2.legend(['Normal', 'Anomaly'])
        ax2.tick_params(axis='x', rotation=45)
        
        # 3. Time of day analysis
        ax3 = axes[1, 0]
        df_plot['timestamp'] = pd.to_datetime(df_plot['timestamp'])
        df_plot['hour'] = df_plot['timestamp'].dt.hour
        hourly_anomalies = df_plot.groupby('hour')['predicted_anomaly'].agg(['sum', 'count'])
        hourly_anomalies['rate'] = (hourly_anomalies['sum'] / hourly_anomalies['count']) * 100
        
        ax3.bar(hourly_anomalies.index, hourly_anomalies['rate'], color=self.colors['anomaly'], alpha=0.7)
        ax3.set_xlabel('Hour of Day', fontsize=12)
        ax3.set_ylabel('Anomaly Rate (%)', fontsize=12)
        ax3.set_title('Anomaly Rate by Hour of Day', fontsize=14, fontweight='bold')
        ax3.set_xticks(range(0, 24))
        ax3.grid(True, alpha=0.3, axis='y')
        
        # 4. Source distribution
        ax4 = axes[1, 1]
        source_counts = df_plot.groupby(['source', 'predicted_anomaly']).size().unstack(fill_value=0)
        source_counts.plot(kind='barh', ax=ax4, color=[self.colors['normal'], self.colors['anomaly']])
        ax4.set_xlabel('Count', fontsize=12)
        ax4.set_ylabel('Source', fontsize=12)
        ax4.set_title('Anomalies by Source System', fontsize=14, fontweight='bold')
        ax4.legend(['Normal', 'Anomaly'])
        
        plt.tight_layout()
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        print(f"📊 Visualization saved to: {output_path}")
        plt.close()
    
    def plot_feature_importance(self, feature_scores, feature_names, output_path='output/feature_importance.png'):
        """Plot feature importance scores"""
        fig, ax = plt.subplots(figsize=(10, 8))
        
        # Sort features by importance
        sorted_idx = np.argsort(feature_scores)[-15:]  # Top 15 features
        sorted_scores = feature_scores[sorted_idx]
        sorted_names = [feature_names[i] for i in sorted_idx]
        
        # Create horizontal bar plot
        bars = ax.barh(range(len(sorted_scores)), sorted_scores, color=self.colors['anomaly'], alpha=0.7)
        ax.set_yticks(range(len(sorted_names)))
        ax.set_yticklabels(sorted_names)
        ax.set_xlabel('Importance Score', fontsize=12)
        ax.set_title('Top 15 Features for Anomaly Detection', fontsize=14, fontweight='bold')
        ax.grid(True, alpha=0.3, axis='x')
        
        # Add value labels
        for i, (bar, score) in enumerate(zip(bars, sorted_scores)):
            ax.text(score, i, f' {score:.3f}', va='center', fontsize=9)
        
        plt.tight_layout()
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        print(f"📊 Feature importance plot saved to: {output_path}")
        plt.close()
    
    def plot_confusion_matrix(self, y_true, y_pred, output_path='output/confusion_matrix.png'):
        """Plot confusion matrix"""
        from sklearn.metrics import confusion_matrix
        
        cm = confusion_matrix(y_true, y_pred)
        
        fig, ax = plt.subplots(figsize=(8, 6))
        sns.heatmap(cm, annot=True, fmt='d', cmap='RdYlGn_r', ax=ax, 
                   xticklabels=['Normal', 'Anomaly'],
                   yticklabels=['Normal', 'Anomaly'])
        ax.set_xlabel('Predicted Label', fontsize=12)
        ax.set_ylabel('True Label', fontsize=12)
        ax.set_title('Confusion Matrix', fontsize=14, fontweight='bold')
        
        plt.tight_layout()
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        print(f"📊 Confusion matrix saved to: {output_path}")
        plt.close()
    
    def print_detection_summary(self, df, predictions):
        """Print summary of detected anomalies"""
        df_summary = df.copy()
        df_summary['predicted_anomaly'] = predictions
        
        print("\n" + "="*70)
        print("ANOMALY DETECTION SUMMARY")
        print("="*70)
        
        total_logs = len(df_summary)
        detected_anomalies = predictions.sum()
        
        print(f"\n📊 Overall Statistics:")
        print(f"  • Total logs analyzed: {total_logs}")
        print(f"  • Anomalies detected: {detected_anomalies}")
        print(f"  • Detection rate: {(detected_anomalies/total_logs)*100:.2f}%")
        
        # Show sample anomalies
        anomaly_samples = df_summary[df_summary['predicted_anomaly'] == 1].head(10)
        
        print(f"\n🚨 Sample Detected Anomalies:")
        print("-" * 70)
        
        for idx, row in anomaly_samples.iterrows():
            severity_emoji = "🔴" if row['severity'] in ['ERROR', 'CRITICAL'] else "🟡"
            print(f"{severity_emoji} [{row['severity']}] {row['timestamp']} | {row['source']}")
            print(f"   Event: {row['event_type']} | {row['message'][:60]}...")
            print()
        
        print("="*70 + "\n")
