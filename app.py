"""Main Entry Point: HDFC BANK | Credit Risk Intelligence Dashboard.

Run with:
    streamlit run app.py
"""

from __future__ import annotations

import sys
from pathlib import Path

import streamlit as st

PROJECT_ROOT = Path(__file__).resolve().parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

# Must be the first Streamlit command executed
st.set_page_config(
    page_title="HDFC Bank | Credit Risk Intelligence",
    page_icon="💳",
    layout="wide",
    initial_sidebar_state="expanded",
)

from components.data_access import (
    check_artifacts,
    load_css,
    load_model_bundle,
    load_portfolio_df,
    load_reports,
)
from components.sidebar import render_sidebar
from views import (
    about,
    customer_analysis,
    dashboard,
    model_performance,
    prediction,
    reports,
    risk_analysis,
    sql_analytics,
)


def main() -> None:
    load_css()

    ok, missing = check_artifacts()
    if not ok:
        st.error("Required project artifacts are missing:")
        for item in missing:
            st.markdown(f"- `{item}`")
        st.info("Run the pipeline first to generate all models, reports, and database tables:\n\n```bash\npython run_pipeline.py\n```")
        st.stop()

    portfolio_df = load_portfolio_df()
    metrics, feat_imp, summary, named_queries = load_reports()
    _model, metadata = load_model_bundle()

    active_page = render_sidebar(metrics=metrics, account_count=len(portfolio_df))

    if active_page == "Dashboard Overview":
        dashboard.render(portfolio_df=portfolio_df, summary=summary)
    elif active_page == "Default Prediction":
        prediction.render(metrics=metrics)
    elif active_page == "Customer Analysis":
        customer_analysis.render(portfolio_df=portfolio_df, metrics=metrics)
    elif active_page == "Risk Analysis":
        risk_analysis.render(portfolio_df=portfolio_df, summary=summary, metadata=metadata)
    elif active_page == "SQL Analytics":
        sql_analytics.render(named_queries=named_queries)
    elif active_page == "Model Performance":
        model_performance.render(metrics=metrics, feat_imp=feat_imp, metadata=metadata)
    elif active_page == "Reports & Downloads":
        reports.render(portfolio_df=portfolio_df, metrics=metrics, summary=summary)
    elif active_page == "About Project":
        about.render(metrics=metrics)
    else:
        dashboard.render(portfolio_df=portfolio_df, summary=summary)


if __name__ == "__main__":
    main()
