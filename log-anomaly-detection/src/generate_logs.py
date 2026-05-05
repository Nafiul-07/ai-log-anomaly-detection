"""
Log Generator Script
Generates synthetic system logs with both normal and anomalous patterns
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# Set random seed for reproducibility
np.random.seed(42)
random.seed(42)

class LogGenerator:
    def __init__(self, num_logs=2500, anomaly_rate=0.05):
        self.num_logs = num_logs
        self.anomaly_rate = anomaly_rate
        self.num_anomalies = int(num_logs * anomaly_rate)
        
        # Define log sources
        self.sources = ['web_server', 'database', 'firewall', 'auth_service', 'api_gateway']
        
        # Define event types
        self.normal_events = [
            'user_login',
            'page_request',
            'database_query',
            'api_call',
            'file_access',
            'config_read'
        ]
        
        self.anomalous_events = [
            'failed_login',
            'unauthorized_access',
            'port_scan',
            'sql_injection_attempt',
            'privilege_escalation',
            'unusual_query',
            'brute_force_attempt',
            'suspicious_file_access'
        ]
        
        # Severity levels
        self.normal_severities = ['INFO', 'DEBUG', 'WARNING']
        self.anomalous_severities = ['ERROR', 'CRITICAL', 'WARNING']
        
    def generate_timestamp(self, index):
        """Generate realistic timestamps"""
        base_time = datetime.now() - timedelta(days=7)
        # Add some randomness to timestamps
        time_offset = timedelta(
            hours=random.randint(0, 168),  # 7 days
            minutes=random.randint(0, 59),
            seconds=random.randint(0, 59)
        )
        return base_time + time_offset
    
    def generate_normal_log(self, index):
        """Generate a normal log entry"""
        timestamp = self.generate_timestamp(index)
        source = random.choice(self.sources)
        event_type = random.choice(self.normal_events)
        severity = random.choice(self.normal_severities)
        
        # Normal patterns
        user_id = f"user_{random.randint(1, 100)}"
        ip_address = f"192.168.{random.randint(1, 255)}.{random.randint(1, 255)}"
        response_time = np.random.normal(200, 50)  # Normal response time
        request_size = np.random.normal(1024, 256)  # Normal request size
        
        message = self._generate_message(event_type, user_id, False)
        
        return {
            'timestamp': timestamp,
            'source': source,
            'event_type': event_type,
            'severity': severity,
            'user_id': user_id,
            'ip_address': ip_address,
            'response_time_ms': max(50, response_time),
            'request_size_bytes': max(100, request_size),
            'message': message,
            'is_anomaly': 0
        }
    
    def generate_anomalous_log(self, index):
        """Generate an anomalous log entry"""
        timestamp = self.generate_timestamp(index)
        source = random.choice(self.sources)
        event_type = random.choice(self.anomalous_events)
        severity = random.choice(self.anomalous_severities)
        
        # Anomalous patterns
        user_id = f"user_{random.randint(1, 100)}"
        
        # Suspicious IP addresses (external/unknown)
        if random.random() > 0.5:
            ip_address = f"{random.randint(1, 223)}.{random.randint(1, 255)}.{random.randint(1, 255)}.{random.randint(1, 255)}"
        else:
            ip_address = f"192.168.{random.randint(1, 255)}.{random.randint(1, 255)}"
        
        # Unusual response times and sizes
        response_time = np.random.normal(2000, 500)  # Very slow
        request_size = np.random.normal(10240, 2560)  # Large requests
        
        message = self._generate_message(event_type, user_id, True)
        
        return {
            'timestamp': timestamp,
            'source': source,
            'event_type': event_type,
            'severity': severity,
            'user_id': user_id,
            'ip_address': ip_address,
            'response_time_ms': max(1000, response_time),
            'request_size_bytes': max(5000, request_size),
            'message': message,
            'is_anomaly': 1
        }
    
    def _generate_message(self, event_type, user_id, is_anomaly):
        """Generate realistic log messages"""
        messages = {
            'user_login': f"{user_id} logged in successfully",
            'page_request': f"GET /api/data - Status: 200",
            'database_query': f"SELECT query executed successfully",
            'api_call': f"API endpoint /v1/users accessed",
            'file_access': f"File /etc/config.yml read by {user_id}",
            'config_read': f"Configuration loaded successfully",
            'failed_login': f"Failed login attempt for {user_id} - Invalid password",
            'unauthorized_access': f"{user_id} attempted to access restricted resource",
            'port_scan': f"Multiple connection attempts detected from IP",
            'sql_injection_attempt': f"Suspicious SQL pattern detected in query",
            'privilege_escalation': f"{user_id} attempted privilege escalation",
            'unusual_query': f"Database query with unusual pattern detected",
            'brute_force_attempt': f"Multiple failed authentication attempts for {user_id}",
            'suspicious_file_access': f"Unusual file access pattern detected for {user_id}"
        }
        return messages.get(event_type, "Unknown event")
    
    def generate_logs(self):
        """Generate complete log dataset"""
        logs = []
        
        # Generate normal logs
        num_normal = self.num_logs - self.num_anomalies
        print(f"Generating {num_normal} normal logs...")
        for i in range(num_normal):
            logs.append(self.generate_normal_log(i))
        
        # Generate anomalous logs
        print(f"Generating {self.num_anomalies} anomalous logs...")
        for i in range(self.num_anomalies):
            logs.append(self.generate_anomalous_log(i))
        
        # Create DataFrame and shuffle
        df = pd.DataFrame(logs)
        df = df.sample(frac=1).reset_index(drop=True)  # Shuffle
        df = df.sort_values('timestamp').reset_index(drop=True)  # Sort by time
        
        return df

def main():
    print("="*60)
    print("Log Anomaly Detection - Synthetic Log Generator")
    print("="*60)
    
    # Generate logs
    generator = LogGenerator(num_logs=2500, anomaly_rate=0.05)
    df = generator.generate_logs()
    
    # Save to CSV
    output_path = 'data/logs.csv'
    df.to_csv(output_path, index=False)
    
    print(f"\n✅ Successfully generated {len(df)} logs")
    print(f"📁 Saved to: {output_path}")
    print(f"\nDataset Statistics:")
    print(f"  - Total logs: {len(df)}")
    print(f"  - Normal logs: {len(df[df['is_anomaly'] == 0])}")
    print(f"  - Anomalous logs: {len(df[df['is_anomaly'] == 1])}")
    print(f"  - Anomaly rate: {(df['is_anomaly'].sum() / len(df)) * 100:.2f}%")
    print(f"\nSeverity Distribution:")
    print(df['severity'].value_counts())
    print(f"\nEvent Type Distribution:")
    print(df['event_type'].value_counts())
    print("\n" + "="*60)

if __name__ == "__main__":
    main()
