import pandas as pd

class DataCleaner:
    def __init__(self, data):
        self.data = data
        self.cleaning_report = {}
    
    def check_missing_values(self):
        """Check for missing values in the data"""
        missing = self.data.isnull().sum()
        print("=== MISSING VALUES ===")
        for column, count in missing.items():
            if count > 0:
                print(f"❌ {column}: {count} missing values")
            else:
                print(f"✅ {column}: No missing values")
        return missing
    
    def remove_duplicates(self):
        """Remove duplicate rows"""
        before = len(self.data)
        self.data = self.data.drop_duplicates()
        after = len(self.data)
        removed = before - after
        print(f"📊 Removed {removed} duplicate rows")
        return removed
    
    def clean_column_names(self):
        """Clean column names (remove spaces, lowercase)"""
        self.data.columns = [col.strip().replace(' ', '_').lower() for col in self.data.columns]
        print("✅ Column names cleaned")
        print(f"New columns: {list(self.data.columns)}")
    
    def get_clean_data(self):
        """Return the cleaned data"""
        return self.data
    def create_churn_flag(self):
     """Create churn risk flag based on watch time"""
     if 'watch_time_hours' in self.data.columns:
        # Simple logic: if watch time < 10 hours, high churn risk
        self.data['churn_risk'] = (self.data['watch_time_hours'] < 10).astype(int)
        print(f"✅ Churn risk flag created: {self.data['churn_risk'].sum()} high-risk customers")
     else:
        print("❌ Watch time column not found for churn analysis")