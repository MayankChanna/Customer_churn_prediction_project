from data_loader import DataLoader
from data_cleaner import DataCleaner
from database_manager import DatabaseManager

# Load data
loader = DataLoader("your_netflix_data.csv")  # ← USE YOUR ACTUAL FILE PATH
loader.load_data()

# Clean data
cleaner = DataCleaner(loader.data)
cleaner.check_missing_values()
cleaner.remove_duplicates()
cleaner.clean_column_names()
cleaner.create_churn_flag()  # ← THIS CREATES CHURN_RISK COLUMN

# Get cleaned data
clean_data = cleaner.get_clean_data()
print(f"🎯 Final clean data: {len(clean_data)} rows")

# 🗃️ DATABASE SETUP
print("\n" + "="*50)
print("🗃️ DATABASE SETUP")
print("="*50)

# Create database and insert data
db_manager = DatabaseManager()
db_manager.create_tables()
db_manager.insert_data(clean_data)

print("🎉 DATABASE CREATION COMPLETE!")



