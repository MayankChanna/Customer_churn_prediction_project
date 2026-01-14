from data_loader import DataLoader
from data_cleaner import DataCleaner

# Load and clean data
loader = DataLoader("your_netflix_data.csv")
loader.load_data()

cleaner = DataCleaner(loader.data)
cleaner.check_missing_values()
cleaner.remove_duplicates()
cleaner.clean_column_names()
clean_data = cleaner.get_clean_data()

# 🎯 NEW: CHURN ANALYSIS
print("\n" + "="*50)
print("🎯 CHURN ANALYSIS")
print("="*50)

# 1. Basic churn risk based on watch time
if 'watch_time_hours' in clean_data.columns:
    low_engagement = clean_data[clean_data['watch_time_hours'] < 10]
    print(f"🚨 {len(low_engagement)} customers with low engagement (<10 hours/month)")
    
    # Churn risk: watch time < 5 hours
    clean_data['churn_risk'] = clean_data['watch_time_hours'] < 5
    churn_count = clean_data['churn_risk'].sum()
    print(f"🔥 {churn_count} high-risk churn customers (watch time < 5 hours)")
    
    # Churn rate
    churn_rate = (churn_count / len(clean_data)) * 100
    print(f"📊 Overall churn risk rate: {churn_rate:.1f}%")

# 2. Analyze by subscription type
if 'subscription_type' in clean_data.columns:
    print("\n=== CHURN RISK BY SUBSCRIPTION ===")
    subscription_churn = clean_data.groupby('subscription_type')['churn_risk'].mean()
    for plan, risk in subscription_churn.items():
        print(f"📦 {plan}: {risk:.1%} churn risk")

# 3. Analyze by country
if 'country' in clean_data.columns:
    print("\n=== TOP 5 COUNTRIES BY CHURN RISK ===")
    country_churn = clean_data.groupby('country')['churn_risk'].mean().sort_values(ascending=False)
    for country, risk in country_churn.head(5).items():
        print(f"🌍 {country}: {risk:.1%} churn risk")