EXEC_SUMMARY = """
SELECT
    (SELECT COUNT(DISTINCT user_id) FROM dim_users) AS total_users,
    (SELECT COUNT(DISTINCT user_id) FROM fact_payments) AS paying_users,
    (SELECT MAX(mrr) FROM kpi_mrr) AS current_mrr,
    (SELECT AVG(churn_rate) FROM kpi_churn) AS avg_churn,
    (SELECT AVG(ltv) FROM kpi_ltv) AS avg_ltv
"""

DAU_TREND = "SELECT date_day, dau FROM kpi_dau ORDER BY date_day"

MAU_TREND = "SELECT date_day, mau FROM kpi_mau ORDER BY date_day"

MRR_TREND = "SELECT date_day, mrr FROM kpi_mrr ORDER BY date_day"

CHURN_TREND = """
SELECT
    month_start,
    active_at_start,
    churned_users,
    churn_rate
FROM kpi_churn
ORDER BY month_start
"""
RETENTION = """
SELECT cohort_month, month_number, retention_rate
FROM kpi_retention_cohort
"""