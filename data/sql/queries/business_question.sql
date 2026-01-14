-- Business Questions for Netflix Churn Analysis

-- 1. Which countries have the highest churn risk?
SELECT 
    Country,
    COUNT(*) as total_users,
    AVG(Watch_Time_Hours) as avg_watch_time
FROM customers
GROUP BY Country
ORDER BY avg_watch_time ASC;

-- 2. What subscription types are most popular by age group?
SELECT 
    Subscription_Type,
    CASE 
        WHEN Age BETWEEN 13 AND 25 THEN '13-25'
        WHEN Age BETWEEN 26 AND 40 THEN '26-40' 
        WHEN Age > 40 THEN '40+'
    END as age_group,
    COUNT(*) as user_count
FROM customers
GROUP BY Subscription_Type, age_group;

-- 3. How does watch time correlate with subscription type?
SELECT 
    Subscription_Type,
    AVG(Watch_Time_Hours) as avg_watch_time,
    MIN(Watch_Time_Hours) as min_watch_time,
    MAX(Watch_Time_Hours) as max_watch_time
FROM customers
GROUP BY Subscription_Type;