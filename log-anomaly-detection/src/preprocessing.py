"""
Data Preprocessing Module
Handles feature engineering and data transformation for anomaly detection
"""

import pandas as pd
import numpy as np
from datetime import datetime
from sklearn.preprocessing import LabelEncoder, StandardScaler

class LogPreprocessor:
    def __init__(self):
        self.label_encoders = {}
        self.scaler = StandardScaler()
        self.feature_names = []
        
    def extract_temporal_features(self, df):
        """Extract time-based features from timestamps"""
        df = df.copy()
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        
        # Extract time components
        df['hour'] = df['timestamp'].dt.hour
        df['day_of_week'] = df['timestamp'].dt.dayofweek
        df['is_weekend'] = (df['day_of_week'] >= 5).astype(int)
        df['is_business_hours'] = ((df['hour'] >= 9) & (df['hour'] <= 17)).astype(int)
        
        # Time since last event (in seconds)
        df = df.sort_values('timestamp')
        df['time_since_last_event'] = df['timestamp'].diff().dt.total_seconds().fillna(0)
        
        return df
    
    def extract_log_features(self, df):
        """Extract features from log content"""
        df = df.copy()
        
        # Message length
        df['message_length'] = df['message'].str.len()
        
        # Character entropy (measure of randomness)
        df['message_entropy'] = df['message'].apply(self._calculate_entropy)
        
        # Count of special characters
        df['special_char_count'] = df['message'].str.count(r'[^a-zA-Z0-9\s]')
        
        # IP address features
        df['ip_is_internal'] = df['ip_address'].str.startswith('192.168').astype(int)
        
        return df
    
    def _calculate_entropy(self, text):
        """Calculate Shannon entropy of a string"""
        if not text:
            return 0
        
        # Count character frequencies
        char_freq = {}
        for char in text:
            char_freq[char] = char_freq.get(char, 0) + 1
        
        # Calculate entropy
        text_len = len(text)
        entropy = 0
        for count in char_freq.values():
            probability = count / text_len
            entropy -= probability * np.log2(probability)
        
        return entropy
    
    def encode_categorical_features(self, df, fit=True):
        """Encode categorical variables"""
        df = df.copy()
        categorical_cols = ['source', 'event_type', 'severity']
        
        for col in categorical_cols:
            if fit:
                self.label_encoders[col] = LabelEncoder()
                df[f'{col}_encoded'] = self.label_encoders[col].fit_transform(df[col])
            else:
                df[f'{col}_encoded'] = self.label_encoders[col].transform(df[col])
        
        return df
    
    def create_aggregated_features(self, df):
        """Create user and IP-based aggregated features"""
        df = df.copy()
        
        # User-based features
        user_stats = df.groupby('user_id').agg({
            'event_type': 'count',
            'severity': lambda x: (x == 'ERROR').sum(),
            'response_time_ms': 'mean'
        }).reset_index()
        
        user_stats.columns = ['user_id', 'user_event_count', 'user_error_count', 'user_avg_response_time']
        df = df.merge(user_stats, on='user_id', how='left')
        
        # IP-based features
        ip_stats = df.groupby('ip_address').agg({
            'event_type': 'count',
            'user_id': 'nunique'
        }).reset_index()
        
        ip_stats.columns = ['ip_address', 'ip_event_count', 'ip_unique_users']
        df = df.merge(ip_stats, on='ip_address', how='left')
        
        return df
    
    def prepare_features(self, df, fit=True):
        """Complete feature engineering pipeline"""
        print("Starting feature engineering...")
        
        # Extract all features
        df = self.extract_temporal_features(df)
        df = self.extract_log_features(df)
        df = self.encode_categorical_features(df, fit=fit)
        df = self.create_aggregated_features(df)
        
        # Select features for modeling
        self.feature_names = [
            'hour', 'day_of_week', 'is_weekend', 'is_business_hours',
            'time_since_last_event', 'response_time_ms', 'request_size_bytes',
            'message_length', 'message_entropy', 'special_char_count',
            'ip_is_internal', 'source_encoded', 'event_type_encoded',
            'severity_encoded', 'user_event_count', 'user_error_count',
            'user_avg_response_time', 'ip_event_count', 'ip_unique_users'
        ]
        
        # Handle any missing values
        X = df[self.feature_names].fillna(0)
        
        # Scale features
        if fit:
            X_scaled = self.scaler.fit_transform(X)
        else:
            X_scaled = self.scaler.transform(X)
        
        print(f"✅ Feature engineering complete. Total features: {len(self.feature_names)}")
        
        return X_scaled, df
    
    def get_feature_names(self):
        """Return list of feature names"""
        return self.feature_names
