
import streamlit as st
import pandas as pd

from analytics.analytics_engine import (
    get_dashboard_metrics,
    get_revenue_by_product,
    get_revenue_by_city,
    get_events_by_type,
    get_daily_revenue,
    get_top_customers,
    get_product_views,
)

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="ShopStream | Business Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# 2. HEADER
# ==========================================

st.title("📊 ShopStream")
st.subheader("Real-Time E-Commerce Analytics")

st.caption(
    "Monitor sales, customer activity, product performance "
    "and business revenue from one dashboard."
)

# ==========================================
# 3. SIDEBAR
# ==========================================

st.sidebar.title("ShopStream Controls")

if st.sidebar.button("🔄 Refresh Dashboard", width="stretch"):
    st.cache_data.clear()
    st.rerun()

st.sidebar.caption("Analytics powered by PostgreSQL")

st.sidebar.divider()

st.sidebar.info(
    "This dashboard displays business insights "
    "from your e-commerce event pipeline."
)

# ==========================================
# 4. DATA LOADING
# ==========================================

@st.cache_data(ttl=30)
def load_dashboard_data():

    return {
        "metrics": get_dashboard_metrics(),
        "products": get_revenue_by_product(),
        "cities": get_revenue_by_city(),
        "events": get_events_by_type(),
        "daily": get_daily_revenue(),
        "customers": get_top_customers(),
        "views": get_product_views(),
    }


# ==========================================
# 5. CHART DATA HELPER
# ==========================================

def prepare_chart_data(rows, x_column, y_column):

    df = pd.DataFrame(rows)

    if df.empty:
        return df

    required = [x_column, y_column]

    missing = [
        column for column in required
        if column not in df.columns
    ]

    if missing:
        raise ValueError(
            f"Missing columns: {missing}"
        )

    df[y_column] = pd.to_numeric(
        df[y_column],
        errors="coerce"
    )

    return df.dropna(subset=[y_column])


# ==========================================
# 6. LOAD DASHBOARD
# ==========================================

try:

    data = load_dashboard_data()
    metrics = data["metrics"]

    if not metrics:
        st.warning("No business data available.")
        st.stop()

    # ======================================
    # BUSINESS OVERVIEW
    # ======================================

    st.header("Business Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Events",
        f"{metrics['total_events']:,}"
    )

    col2.metric(
        "Total Purchases",
        f"{metrics['total_purchases']:,}"
    )

    col3.metric(
        "Total Revenue",
        f"₹{float(metrics['total_revenue']):,.2f}"
    )

    col4, col5, col6 = st.columns(3)

    col4.metric(
        "Average Order Value",
        f"₹{float(metrics['average_order_value']):,.2f}"
    )

    col5.metric(
        "Product Views",
        f"{metrics['total_views']:,}"
    )

    col6.metric(
        "Add to Cart",
        f"{metrics['total_add_to_cart']:,}"
    )

    st.divider()

    # ======================================
    # REVENUE ANALYTICS
    # ======================================

    st.header("💰 Revenue Analytics")

    left, right = st.columns(2)

    with left:

        st.subheader("Revenue by Product")

        products = prepare_chart_data(
            data["products"],
            "product_id",
            "product_revenue"
        )

        if not products.empty:
            st.bar_chart(
                products,
                x="product_id",
                y="product_revenue"
            )
        else:
            st.info("No product revenue available.")

    with right:

        st.subheader("Revenue by City")

        cities = prepare_chart_data(
            data["cities"],
            "city",
            "city_revenue"
        )

        if not cities.empty:
            st.bar_chart(
                cities,
                x="city",
                y="city_revenue"
            )
        else:
            st.info("No city revenue available.")

    st.divider()

    # ======================================
    # CUSTOMER ANALYTICS
    # ======================================

    st.header("👥 Customer Analytics")

    customers = pd.DataFrame(data["customers"])

    if not customers.empty:

        st.dataframe(
            customers,
            width="stretch",
            hide_index=True
        )

    else:
        st.info("No customer purchase data available.")

    st.divider()

    # ======================================
    # PRODUCT PERFORMANCE
    # ======================================

    st.header("📦 Product Performance")

    views = prepare_chart_data(
        data["views"],
        "product_id",
        "total_views"
    )

    if not views.empty:

        st.bar_chart(
            views,
            x="product_id",
            y="total_views"
        )

    else:
        st.info("No product view data available.")

    st.divider()

    # ======================================
    # CUSTOMER ACTIVITY
    # ======================================

    st.header("📈 Customer Activity")

    events = prepare_chart_data(
        data["events"],
        "event_type",
        "total_events"
    )

    if not events.empty:

        st.bar_chart(
            events,
            x="event_type",
            y="total_events"
        )

    else:
        st.info("No customer activity available.")

    st.divider()

    # ======================================
    # DAILY REVENUE
    # ======================================

    st.header("📅 Daily Revenue")

    daily = prepare_chart_data(
        data["daily"],
        "sale_date",
        "daily_revenue"
    )

    if not daily.empty:

        daily["sale_date"] = (
            daily["sale_date"].astype(str)
        )

        st.line_chart(
            daily,
            x="sale_date",
            y="daily_revenue"
        )

    else:
        st.info("No daily revenue available.")

    # ======================================
    # FOOTER
    # ======================================

    st.divider()

    st.caption(
        "ShopStream | Real-Time Data Engineering "
        "and E-Commerce Analytics Platform"
    )

except Exception as error:

    st.error("ShopStream dashboard encountered an error.")

    st.exception(error)

    st.info(
        "Check the PostgreSQL connection and analytics queries."
    )
