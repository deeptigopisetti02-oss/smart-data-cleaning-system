
import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(
    page_title="AI Data Quality Intelligence System",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Data Quality Intelligence System")
st.caption("Upload → Audit → Clean → Analyze → Report")

uploaded_file = st.file_uploader(
    "Upload CSV File",
    type=["csv"]
)

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    # -------------------------
    # METRICS
    # -------------------------

    total_records = len(df)
    total_columns = len(df.columns)

    missing_values = int(df.isnull().sum().sum())
    duplicate_rows = int(df.duplicated().sum())

    total_cells = max(
        1,
        df.shape[0] * df.shape[1]
    )

    quality_score = max(
        0,
        100 - (
            (missing_values / total_cells) * 100
            + (duplicate_rows / max(1, total_records)) * 100
        )
    )

    # -------------------------
    # CLEAN DATA
    # -------------------------

    cleaned_df = df.copy()

    # Convert Age column if present
    if "Age" in cleaned_df.columns:
        cleaned_df["Age"] = pd.to_numeric(
            cleaned_df["Age"],
            errors="coerce"
        )

    cleaned_df = cleaned_df.drop_duplicates()

    for col in cleaned_df.columns:

        if pd.api.types.is_numeric_dtype(
            cleaned_df[col]
        ):
            cleaned_df[col] = cleaned_df[col].fillna(
                cleaned_df[col].mean()
            )
        else:
            cleaned_df[col] = cleaned_df[col].fillna(
                "Unknown"
            )

    # -------------------------
    # KPI SECTION
    # -------------------------

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Records",
        total_records
    )

    c2.metric(
        "Missing Values",
        missing_values
    )

    c3.metric(
        "Duplicate Rows",
        duplicate_rows
    )

    c4.metric(
        "Quality Score",
        f"{quality_score:.1f}%"
    )

    st.progress(int(min(quality_score, 100)))

    # -------------------------
    # TABS
    # -------------------------

    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "📁 Upload Dataset",
        "📊 Data Audit",
        "🧹 Data Cleaning",
        "🤖 AI Insights",
        "📑 Reports",
        "⬇ Download"
    ])

    # -------------------------
    # TAB 1
    # -------------------------

    with tab1:

        st.subheader("Dataset Preview")

        st.dataframe(df)

        st.write(
            f"Rows: {df.shape[0]}"
        )

        st.write(
            f"Columns: {df.shape[1]}"
        )

    # -------------------------
    # TAB 2
    # -------------------------

    with tab2:

        st.subheader(
            "Data Quality Audit"
        )

        st.write(
            f"Missing Values: {missing_values}"
        )

        st.write(
            f"Duplicate Rows: {duplicate_rows}"
        )

        st.write(
            f"Quality Score: {quality_score:.2f}%"
        )

        st.bar_chart(
            df.isnull().sum()
        )

    # -------------------------
    # TAB 3
    # -------------------------

    with tab3:

        st.subheader(
            "Cleaned Dataset"
        )

        st.success(
            "Missing values handled"
        )

        st.success(
            "Duplicate rows removed"
        )

        st.dataframe(cleaned_df)

    # -------------------------
    # TAB 4
    # -------------------------

    with tab4:

        st.subheader(
            "AI Insights"
        )

        st.info(
            f"""
Dataset contains {missing_values} missing values.

{duplicate_rows} duplicate records detected.

Current quality score:
{quality_score:.2f}%

Dataset is suitable for analysis after cleaning.
"""
        )

    # -------------------------
    # TAB 5
    # -------------------------

    with tab5:

        st.subheader(
            "Automated Report"
        )

        report = f"""
DATA QUALITY REPORT

Dataset Name:
{uploaded_file.name}

Total Records:
{total_records}

Total Columns:
{total_columns}

Missing Values:
{missing_values}

Duplicate Rows:
{duplicate_rows}

Quality Score:
{quality_score:.2f}%

Status:
READY FOR ANALYSIS
"""

        st.text(report)

    # -------------------------
    # TAB 6
    # -------------------------

    with tab6:

        csv = cleaned_df.to_csv(
            index=False
        )

        st.download_button(
            "⬇ Download Cleaned Dataset",
            data=csv,
            file_name="cleaned_data.csv",
            mime="text/csv"
        )

        st.download_button(
            "⬇ Download Report",
            data=report,
            file_name="quality_report.txt",
            mime="text/plain"
        )

else:

    st.info(
        "Upload a CSV file to begin analysis."
    )

