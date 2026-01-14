import pandas as pd

class DataLoader:
    def __init__(self, file_path):
        self.file_path = r"D:\netflix_users.csv"
        self.data = None
    
    def load_data(self):
        """Load the Netflix CSV file"""
        try:
            self.data = pd.read_csv(self.file_path)
            print("✅ Data loaded successfully!")
            print(f"📊 Found {len(self.data)} rows and {len(self.data.columns)} columns")
            return True
        except Exception as e:
            print(f"❌ Error loading data: {e}")
            return False
    
    def show_basic_info(self):
        """Show basic information about the data"""
        if self.data is not None:
            print("\n=== BASIC DATA INFO ===")
            print(f"Columns: {list(self.data.columns)}")
            print(f"First 3 rows:")
            print(self.data.head(3))
        else:
            print("❌ No data loaded yet")

# Test the class
if __name__ == "__main__":
    # REPLACE THIS WITH YOUR ACTUAL FILE PATH
    loader = DataLoader("your_netflix_file_path.csv")
    loader.load_data()
    loader.show_basic_info()