
# ==========================================
# SHOPSTREAM - ANALYTICS ENGINE
# ==========================================

from storage.database import get_connection

from analytics.sql_queries import (
    TOTAL_EVENTS_QUERY,
    TOTAL_PURCHASES_QUERY,
    TOTAL_REVENUE_QUERY,
    AVERAGE_ORDER_VALUE_QUERY,
    REVENUE_BY_PRODUCT_QUERY,
    REVENUE_BY_CITY_QUERY,
    EVENTS_BY_TYPE_QUERY,
    PURCHASES_BY_PRODUCT_QUERY,
    TOP_CUSTOMERS_QUERY,
    PRODUCT_VIEWS_QUERY,
    PURCHASES_BY_CITY_QUERY,
    PRODUCTS_WITHOUT_PURCHASES_QUERY,
    REPEAT_CUSTOMERS_QUERY,
    DAILY_REVENUE_QUERY,
    DASHBOARD_METRICS_QUERY
)


def execute_query(query, fetch_one=False):
    """
    Execute a SQL query and return its results.

    fetch_one=True  -> Return one record.
    fetch_one=False -> Return all records.
    """

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(query)

        if cursor.description is None:
            return None

        columns = [column[0] for column in cursor.description]

        if fetch_one:
            row = cursor.fetchone()

            if row is None:
                return None

            return dict(zip(columns, row))

        rows = cursor.fetchall()

        return [
            dict(zip(columns, row))
            for row in rows
        ]

    finally:
        cursor.close()
        connection.close()


# ==========================================
# DASHBOARD METRICS
# ==========================================

def get_dashboard_metrics():
    return execute_query(
        DASHBOARD_METRICS_QUERY,
        fetch_one=True
    )


# ==========================================
# INDIVIDUAL ANALYTICS FUNCTIONS
# ==========================================

def get_total_events():
    return execute_query(
        TOTAL_EVENTS_QUERY,
        fetch_one=True
    )


def get_total_purchases():
    return execute_query(
        TOTAL_PURCHASES_QUERY,
        fetch_one=True
    )


def get_total_revenue():
    return execute_query(
        TOTAL_REVENUE_QUERY,
        fetch_one=True
    )


def get_average_order_value():
    return execute_query(
        AVERAGE_ORDER_VALUE_QUERY,
        fetch_one=True
    )


def get_revenue_by_product():
    return execute_query(REVENUE_BY_PRODUCT_QUERY)


def get_revenue_by_city():
    return execute_query(REVENUE_BY_CITY_QUERY)


def get_events_by_type():
    return execute_query(EVENTS_BY_TYPE_QUERY)


def get_purchases_by_product():
    return execute_query(PURCHASES_BY_PRODUCT_QUERY)


def get_top_customers():
    return execute_query(TOP_CUSTOMERS_QUERY)


def get_product_views():
    return execute_query(PRODUCT_VIEWS_QUERY)


def get_purchases_by_city():
    return execute_query(PURCHASES_BY_CITY_QUERY)


def get_products_without_purchases():
    return execute_query(PRODUCTS_WITHOUT_PURCHASES_QUERY)


def get_repeat_customers():
    return execute_query(REPEAT_CUSTOMERS_QUERY)


def get_daily_revenue():
    return execute_query(DAILY_REVENUE_QUERY)
