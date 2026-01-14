import psycopg2
import pandas as pd
import os

class DatabaseManager:
    def __init__(self):
        # UPDATE WITH YOUR ACTUAL PASSWORD
        self.host = "localhost"
        self.database = "netflix_churn"
        self.user = "postgres"
        self.password = "mayank0987"  # ← REPLACE THIS
        self.port = "5432"
    
    def create_connection(self):
        """Create direct PostgreSQL connection"""
        try:
            conn = psycopg2.connect(
                host=self.host,
                database=self.database,
                user=self.user,
                password=self.password,
                port=self.port
            )
            return conn
        except Exception as e:
            print(f"❌ PostgreSQL connection failed: {e}")
            return None
    
    def create_tables(self):
        """Create tables in PostgreSQL using direct connection"""
        try:
            conn = self.create_connection()
            cursor = conn.cursor()
            
            # Simple table creation - PostgreSQL compatible
            create_table_sql = """
            CREATE TABLE IF NOT EXISTS customers (
                user_id TEXT PRIMARY KEY,
                name TEXT,
                age INTEGER,
                country TEXT,
                subscription_type TEXT,
                watch_time_hours REAL,
                favorite_genre TEXT,
                last_login TEXT,
                churn_risk INTEGER
            );
            """
            
            cursor.execute(create_table_sql)
            conn.commit()
            cursor.close()
            conn.close()
            
            print("✅ PostgreSQL tables created successfully!")
            return True
        except Exception as e:
            print(f"❌ Error creating tables: {e}")
            return False
    
    def insert_data(self, clean_data):
        """Insert data into PostgreSQL using pandas"""
        try:
            # Use SQLAlchemy just for pandas insertion (it works better)
            from sqlalchemy import create_engine
            engine = create_engine(f'postgresql://{self.user}:{self.password}@{self.host}:{self.port}/{self.database}')
            clean_data.to_sql('customers', engine, if_exists='replace', index=False)
            print(f"✅ Data inserted into PostgreSQL: {len(clean_data)} records")
            return True
        except Exception as e:
            print(f"❌ Error inserting data: {e}")
            return False