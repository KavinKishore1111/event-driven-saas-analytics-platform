import streamlit as st
import plotly.express as px
import pandas as pd

from database import run_query
import queries as q

st.set_page_config(
    page_title="Startup Analytics Platform",
    layout="wide"
)

st.title("📊 Event-Driven SaaS Analytics Platform")

# =====================================
# Sidebar Navigation
# =====================================
section = st.sidebar.radio(
    "Navigate",
    [
        "Home",
        "Executive Overview",
        "Growth",
        "Revenue",
        "Retention",
        "User Value"
    ]
)

# =====================================
# HOME PAGE
# =====================================
if section == "Home":

    st.header("Event-Driven SaaS Analytics Platform")

    st.markdown("""
    This system simulates a subscription-based SaaS product and builds a 
    production-style analytics stack end-to-end.

    The platform models realistic lifecycle behaviors:
    - User acquisition & signup
    - Session activity & feature usage
    - Subscription upgrades
    - Recurring billing
    - Churn & reactivation
    """)

    st.divider()

    # ============================
    # DATA FLOW ARCHITECTURE
    # ============================

    st.subheader("🏗 System Architecture & Data Flow")

    st.markdown("""
    This diagram illustrates the end-to-end data flow from event generation 
    to warehouse modeling and KPI dashboard consumption.
    """)

    st.image("images/SaasArchW.png", use_container_width=True)

    st.caption("""
        Events are generated synthetically, stored in PostgreSQL,
        transformed using dbt into a star schema,
        aggregated into KPI marts,
        and visualized via Streamlit.
        """)

    st.divider()

    # ============================
    # SYSTEM ARCHITECTURE
    # ============================

    st.subheader("🏗 System Architecture")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### 🔹 Data Generation")
        st.markdown("""
        - Python event simulation engine  
        - User lifecycle modeling  
        - Upgrade & churn logic  
        - Recurring payment simulation  
        """)

    with col2:
        st.markdown("### 🔹 Data Warehouse")
        st.markdown("""
        - PostgreSQL raw event table  
        - dbt staging layer  
        - Star schema (facts & dimensions)  
        - KPI materialized views  
        """)

    with col3:
        st.markdown("### 🔹 Analytics Layer")
        st.markdown("""
        - KPI aggregation (MRR, DAU, MAU, LTV, Churn)  
        - Cohort retention modeling  
        - Streamlit BI dashboard  
        - Interactive visualizations  
        """)

    st.divider()

    st.markdown("### 📊 Warehouse Modeling Approach")

    st.markdown("""
    **Bronze Layer**
    - `raw_user_events` (immutable event store)

    **Silver Layer**
    - Staging models (cleaned & typed)
    - Dimension tables (dim_users, dim_plan, dim_date, dim_event_type)
    - Fact tables (fact_user_activity, fact_payments, fact_subscriptions)

    **Gold Layer**
    - KPI models (kpi_mrr, kpi_churn, kpi_ltv, kpi_retention_cohort)
    """)

    st.divider()

    st.caption("Navigate using the sidebar to explore business KPIs.")

# =====================================
# EXECUTIVE OVERVIEW
# =====================================
elif section == "Executive Overview":

    st.header("Executive Overview")
    st.caption("High-level business health indicators.")

    summary = run_query(q.EXEC_SUMMARY)

    col1, col2, col3, col4, col5 = st.columns(5)

    col1.metric("Total Users", f"{int(summary['total_users'][0]):,}")
    col2.metric("Paying Users", f"{int(summary['paying_users'][0]):,}")
    col3.metric("Current MRR", f"₹{int(summary['current_mrr'][0]):,}")
    col4.metric("Latest Monthly Churn", f"{round(summary['avg_churn'][0]*100,2)}%")
    col5.metric("Average LTV", f"₹{int(summary['avg_ltv'][0]):,}")

# =====================================
# GROWTH
# =====================================
elif section == "Growth":

    st.header("User Growth & Engagement")
    st.caption("Daily and monthly active user trends.")

    dau = run_query(q.DAU_TREND)
    mau = run_query(q.MAU_TREND)

    fig_dau = px.line(
        dau,
        x="date_day",
        y="dau",
        title="Daily Active Users"
    )

    fig_mau = px.line(
        mau,
        x="date_day",
        y="mau",
        title="Monthly Active Users"
    )

    st.plotly_chart(fig_dau, use_container_width=True)
    st.plotly_chart(fig_mau, use_container_width=True)

# =====================================
# REVENUE
# =====================================
elif section == "Revenue":

    st.header("Revenue & Monetization")
    st.caption("Monthly Recurring Revenue trend.")

    mrr = run_query(q.MRR_TREND)

    fig_mrr = px.line(
        mrr,
        x="date_day",
        y="mrr",
        markers=True,
        title="Monthly Recurring Revenue"
    )

    st.plotly_chart(fig_mrr, use_container_width=True)

# =====================================
# RETENTION
# =====================================
elif section == "Retention":

    st.header("Churn & Retention Analysis")
    st.caption("Subscriber stability and cohort performance.")

    churn = run_query(q.CHURN_TREND)
    retention = run_query(q.RETENTION)

    # ---- Churn Trend ----
    fig_churn = px.line(
        churn,
        x="month_start",
        y="churn_rate",
        markers=True,
        title="Monthly Churn Rate"
    )

    st.plotly_chart(fig_churn, use_container_width=True)

    # ---- Churn Breakdown Table ----
    st.subheader("Monthly Churn Breakdown")

    churn_display = churn.copy()
    churn_display["churn_rate (%)"] = (churn_display["churn_rate"] * 100).round(2)

    st.dataframe(
        churn_display[["month_start", "active_at_start", "churned_users", "churn_rate (%)"]]
    )

    # ---- Cohort Heatmap ----
    st.subheader("Retention Cohort Heatmap")

    pivot = retention.pivot(
        index="cohort_month",
        columns="month_number",
        values="retention_rate"
    )

    pivot_pct = pivot * 100

    fig_heatmap = px.imshow(
        pivot_pct,
        text_auto=".1f",
        aspect="auto",
        color_continuous_scale="Blues",
        title="Subscription Retention Cohort (%)"
    )

    st.plotly_chart(fig_heatmap, use_container_width=True)

# =====================================
# USER VALUE
# =====================================
elif section == "User Value":

    st.header("💰 Customer Lifetime Value (LTV) Analysis")

    st.markdown("""
Customer Lifetime Value (LTV) represents the **total revenue (₹)** generated 
by a customer during their entire subscription lifecycle.

This analysis helps answer key business questions:

• Are we dependent on a small group of high-value customers?  
• What does a typical customer contribute in revenue?  
• Is revenue evenly distributed or concentrated?  
• Where should retention efforts be focused?  

The chart below visualizes how revenue (in ₹) is distributed across all customers.
""")

    # Fetch LTV data
    ltv = run_query("SELECT ltv FROM kpi_ltv")

    # Calculate statistics
    avg_ltv = ltv["ltv"].mean()
    median_ltv = ltv["ltv"].median()
    high_value_threshold = ltv["ltv"].quantile(0.75)

    # KPI Summary Cards
    col1, col2 = st.columns(2)
    col1.metric("Average LTV (₹)", f"₹ {avg_ltv:,.0f}")
    col2.metric("Median LTV (₹)", f"₹ {median_ltv:,.0f}")

    st.markdown("---")

    # Create histogram
    fig_ltv = px.histogram(
        ltv,
        x="ltv",
        nbins=30,
        title="Customer Lifetime Value Distribution (₹)",
    )

    # Improve axis formatting
    fig_ltv.update_layout(
        xaxis_title="Customer Lifetime Value (Total Revenue in ₹)",
        yaxis_title="Number of Customers",
        bargap=0.1
    )

    # Format x-axis as currency
    fig_ltv.update_xaxes(tickprefix="₹ ")

    # Average line
    fig_ltv.add_vline(
        x=avg_ltv,
        line_dash="dash",
        line_color="green",
        annotation_text=f"Average: ₹ {avg_ltv:,.0f}",
        annotation_position="top left"
    )

    # Median line
    fig_ltv.add_vline(
        x=median_ltv,
        line_dash="dot",
        line_color="orange",
        annotation_text=f"Median: ₹ {median_ltv:,.0f}",
        annotation_position="top right"
    )

    # High Value Segment highlight
    fig_ltv.add_vrect(
        x0=high_value_threshold,
        x1=ltv["ltv"].max(),
        fillcolor="red",
        opacity=0.08,
        line_width=0,
        annotation_text="High Value Segment (Top 25%)",
        annotation_position="top right"
    )

    st.plotly_chart(fig_ltv, use_container_width=True)

    st.markdown("""
### 📊 Key Interpretation

- The **green dashed line** shows the average revenue generated per customer (₹).
- The **orange dotted line** shows the median — the typical customer contribution.
- The shaded red region highlights the **top 25% high-value customers**.

If the average is significantly higher than the median, revenue is driven by a smaller group of high-value users — 
indicating potential dependency on premium subscribers.

Understanding this distribution helps guide:

• Retention strategy  
• Upsell targeting  
• Pricing optimization  
• High-value customer segmentation  
""")
    
# import streamlit as st
# import plotly.express as px


# from database import run_query
# import queries as q

# st.set_page_config(
#     page_title="Startup Analytics Platform",
#     layout="wide"
# )

# st.title("📊 Event-Driven SaaS Analytics Platform")


# # Sidebar Navigation

# section = st.sidebar.radio(
#     "Navigate",
#     ["Executive Overview", "Growth", "Revenue", "Retention", "User Value"]
# )


# # Executive Overview

# if section == "Executive Overview":

#     st.subheader("Executive Summary")

#     summary = run_query(q.EXEC_SUMMARY)

#     col1, col2, col3, col4, col5 = st.columns(5)

#     col1.metric("Total Users", f"{int(summary['total_users'][0]):,}")
#     col2.metric("Paying Users", f"{int(summary['paying_users'][0]):,}")
#     col3.metric("Current MRR", f"₹{int(summary['current_mrr'][0]):,}")
#     col4.metric("Avg Monthly Churn", f"{round(summary['avg_churn'][0]*100,2)}%")
#     col5.metric("Avg LTV", f"₹{int(summary['avg_ltv'][0]):,}")


# # Growth

# elif section == "Growth":

#     st.subheader("User Growth")

#     dau = run_query(q.DAU_TREND)
#     mau = run_query(q.MAU_TREND)

#     fig_dau = px.line(dau, x="date_day", y="dau", title="Daily Active Users")
#     fig_mau = px.line(mau, x="date_day", y="mau", title="Monthly Active Users")

#     st.plotly_chart(fig_dau, use_container_width=True)
#     st.plotly_chart(fig_mau, use_container_width=True)


# # Revenue

# elif section == "Revenue":

#     st.subheader("Revenue & MRR(Monthly Recurring Revenue)")

#     mrr = run_query(q.MRR_TREND)

#     fig_mrr = px.line(
#         mrr,
#         x="date_day",
#         y="mrr",
#         markers=True,
#         title="Monthly Recurring Revenue"
#     )

#     st.plotly_chart(fig_mrr, use_container_width=True)


# # Retention

# elif section == "Retention":

#     st.subheader("Churn & Retention")

#     churn = run_query(q.CHURN_TREND)
#     retention = run_query(q.RETENTION)

#     # ----- Churn Trend Line -----
#     fig_churn = px.line(
#         churn,
#         x="month_start",
#         y="churn_rate",
#         markers=True,
#         title="Monthly Churn Rate"
#     )

#     st.plotly_chart(fig_churn, use_container_width=True)

#     # ----- Churn Table -----
#     st.subheader("Monthly Churn Breakdown")

#     churn_display = churn.copy()
#     churn_display["churn_rate"] = (churn_display["churn_rate"] * 100).round(2)

#     st.dataframe(churn_display)

#     # ----- Cohort Heatmap -----
#     st.subheader("Retention Cohort Heatmap")

#     pivot = retention.pivot(
#         index="cohort_month",
#         columns="month_number",
#         values="retention_rate"
#     )


#     pivot_pct = pivot * 100

#     fig_heatmap = px.imshow(
#         pivot_pct,
#         text_auto=".1f",
#         aspect="auto",
#         color_continuous_scale="Blues",
#         title="Subscription Retention Cohort (%)"
#     )

#     st.plotly_chart(fig_heatmap, use_container_width=True)


# # User Value

# elif section == "User Value":

#     st.subheader("Lifetime Value Analysis")

#     ltv = run_query("SELECT ltv FROM kpi_ltv")

#     fig_ltv = px.histogram(
#         ltv,
#         x="ltv",
#         nbins=30,
#         title="LTV Distribution"
#     )

#     st.plotly_chart(fig_ltv, use_container_width=True)