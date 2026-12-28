"""End-to-end orchestrator for Credit Card Default Prediction & Portfolio Risk Optimization.

Usage:
    python run_pipeline.py
    python run_pipeline.py --force-download
"""

from __future__ import annotations

import argparse
import time

from src.config import ensure_directories
from src.data_loader import load_dataset
from src.db_manager import build_database, parse_named_queries, run_query, save_predictions_to_db
from src.train import train_and_evaluate


def main() -> None:
    parser = argparse.ArgumentParser(description="Run full credit risk ML & SQL pipeline.")
    parser.add_argument(
        "--force-download",
        action="store_true",
        help="Re-download dataset instead of reading local cache.",
    )
    args = parser.parse_args()

    t0 = time.perf_counter()
    print("=" * 72)
    print(" Credit Card Default Prediction & Portfolio Risk Optimization Pipeline ")
    print("=" * 72)

    ensure_directories()

    # Step 1: Load / Download Data
    raw_df, data_source = load_dataset(force_download=args.force_download)
    print(f"[pipeline] Data Source : {data_source}")
    print(f"[pipeline] Rows / Cols : {raw_df.shape[0]:,} x {raw_df.shape[1]}")
    print(f"[pipeline] Default Rate: {raw_df['default_next_month'].mean() * 100:.2f}%")

    # Step 2: Build Normalized SQLite Database
    build_database(raw_df)

    # Step 3: Train, Evaluate, Optimize & Save Models/Reports
    scored_df, metrics = train_and_evaluate(raw_df, data_source=data_source)

    # Step 4: Save Out-of-Sample Predictions back into SQLite
    save_predictions_to_db(scored_df, model_name=metrics["champion_model"])

    # Step 5: Smoke-test SQL analytical views & queries
    queries = parse_named_queries()
    kpi = run_query(queries["Portfolio KPI Summary"])
    print("\n[pipeline] SQL Portfolio KPI Summary:")
    print(kpi.to_string(index=False))

    elapsed = time.perf_counter() - t0
    print("\n" + "=" * 72)
    print(f" Pipeline complete in {elapsed:.1f}s!")
    print(f" Champion Model : {metrics['champion_model']} (ROC-AUC={metrics['models'][metrics['champion_model']]['roc_auc']:.4f})")
    print(f" Launch Dashboard: streamlit run app/dashboard.py")
    print("=" * 72)


if __name__ == "__main__":
    main()
