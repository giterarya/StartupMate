
# ==========================================
# SHOPSTREAM - SQL ANALYTICS QUERIES
# ==========================================

# 1. Total events
TOTAL_EVENTS_QUERY = """
SELECT COUNT(*) AS total_events
FROM events;
"""

# 2. Total purchases
TOTAL_PURCHASES_QUERY = """
SELECT COUNT(*) AS total_purchases
FROM events
WHERE event_type = 'purchase';
"""

# 3. Total revenue
TOTAL_REVENUE_QUERY = """
SELECT COALESCE(SUM(total_amount), 0) AS total_revenue
FROM events
WHERE event_type = 'purchase';
"""

# 4. Average order value
AVERAGE_ORDER_VALUE_QUERY = """
SELECT COALESCE(AVG(total_amount), 0) AS average_order_value
FROM events
WHERE event_type = 'purchase';
"""

# 5. Revenue by product
REVENUE_BY_PRODUCT_QUERY = """
SELECT
    product_id,
    SUM(total_amount) AS product_revenue
FROM events
WHERE event_type = 'purchase'
GROUP BY product_id
ORDER BY product_revenue DESC;
"""

# 6. Revenue by city
REVENUE_BY_CITY_QUERY = """
SELECT
    city,
    SUM(total_amount) AS city_revenue
FROM events
WHERE event_type = 'purchase'
GROUP BY city
ORDER BY city_revenue DESC;
"""

# 7. Event counts by type
EVENTS_BY_TYPE_QUERY = """
SELECT
    event_type,
    COUNT(*) AS total_events
FROM events
GROUP BY event_type
ORDER BY total_events DESC;
"""

# 8. Purchases by product
PURCHASES_BY_PRODUCT_QUERY = """
SELECT
    product_id,
    COUNT(*) AS total_purchases
FROM events
WHERE event_type = 'purchase'
GROUP BY product_id
ORDER BY total_purchases DESC;
"""

# 9. Top 5 customers by spending
TOP_CUSTOMERS_QUERY = """
SELECT
    user_id,
    COUNT(*) AS total_purchases,
    SUM(total_amount) AS total_spent
FROM events
WHERE event_type = 'purchase'
GROUP BY user_id
ORDER BY total_spent DESC
LIMIT 5;
"""

# 10. Product views
PRODUCT_VIEWS_QUERY = """
SELECT
    product_id,
    COUNT(*) AS total_views
FROM events
WHERE event_type = 'view_product'
GROUP BY product_id
ORDER BY total_views DESC;
"""

# 11. Purchases by city
PURCHASES_BY_CITY_QUERY = """
SELECT
    city,
    COUNT(*) AS total_purchases
FROM events
WHERE event_type = 'purchase'
GROUP BY city
ORDER BY total_purchases DESC;
"""

# 12. Products with zero purchases
PRODUCTS_WITHOUT_PURCHASES_QUERY = """
SELECT DISTINCT p.product_id
FROM events p
WHERE NOT EXISTS (
    SELECT 1
    FROM events e
    WHERE e.product_id = p.product_id
      AND e.event_type = 'purchase'
)
ORDER BY p.product_id;
"""

# 13. Repeat customers
REPEAT_CUSTOMERS_QUERY = """
SELECT
    user_id,
    COUNT(*) AS total_purchases,
    SUM(total_amount) AS total_spent
FROM events
WHERE event_type = 'purchase'
GROUP BY user_id
HAVING COUNT(*) > 1
ORDER BY total_purchases DESC;
"""

# 14. Daily revenue
DAILY_REVENUE_QUERY = """
SELECT
    DATE(event_time) AS sale_date,
    SUM(total_amount) AS daily_revenue
FROM events
WHERE event_type = 'purchase'
GROUP BY DATE(event_time)
ORDER BY sale_date;
"""

# 15. Combined dashboard metrics
DASHBOARD_METRICS_QUERY = """
SELECT
    COUNT(*) AS total_events,

    COUNT(*) FILTER (
        WHERE event_type = 'purchase'
    ) AS total_purchases,

    COALESCE(SUM(total_amount) FILTER (
        WHERE event_type = 'purchase'
    ), 0) AS total_revenue,

    COALESCE(AVG(total_amount) FILTER (
        WHERE event_type = 'purchase'
    ), 0) AS average_order_value,

    COUNT(*) FILTER (
        WHERE event_type = 'view_product'
    ) AS total_views,

    COUNT(*) FILTER (
        WHERE event_type = 'add_to_cart'
    ) AS total_add_to_cart

FROM events;
"""
