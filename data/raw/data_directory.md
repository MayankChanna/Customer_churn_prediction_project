# Netflix User Dataset - Data Dictionary

## 📋 Overview
Complete documentation of all columns in the dataset for reference during analysis.

## 🗂️ Column Definitions

### User_ID
- **Description**: Unique identifier for each Netflix user
- **Data Type**: String or Integer
- **Example**: "USR_001" or 1001
- **Notes**: Primary key for database relationships

### Name  
- **Description**: Randomly generated user name
- **Data Type**: String
- **Example**: "John Smith"
- **Notes**: Synthetic data for privacy

### Age
- **Description**: Age of the user in years
- **Data Type**: Integer
- **Range**: 13 to 80 years
- **Notes**: Important for demographic segmentation

### Country
- **Description**: User's country of residence
- **Data Type**: String
- **Values**: 10 different countries
- **Notes**: Geographic analysis and regional trends

### Subscription_Type
- **Description**: Netflix subscription plan
- **Data Type**: String
- **Values**: "Basic", "Standard", "Premium"
- **Notes**: Key for revenue analysis and plan preferences

### Watch_Time_Hours
- **Description**: Total hours watched in the last month
- **Data Type**: Decimal/Integer
- **Notes**: Primary engagement metric for churn prediction

### Favorite_Genre
- **Description**: User's preferred content genre
- **Data Type**: String
- **Example**: "Action", "Comedy", "Drama"
- **Notes**: Content preference analysis

### Last_Login
- **Description**: Last recorded login date
- **Data Type**: Date
- **Range**: Past year
- **Notes**: Critical for churn detection and user activity