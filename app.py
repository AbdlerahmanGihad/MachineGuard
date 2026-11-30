
import streamlit as st
import pandas as pd
import plotly.express as px

from src.prediction import predict_rul


st.set_page_config(
    page_title="MachineGuard",
    page_icon="⚙️",
    layout="wide"
)

st.title("⚙️ MachineGuard")
st.subheader("Predictive Maintenance & Failure Intelligence")

st.write(
    "Analyze engine sensor readings and predict "
    "Remaining Useful Life (RUL)."
)

st.divider()

uploaded_file = st.file_uploader(
    "Upload Engine Sensor Data",
    type=["txt", "csv"]
)

columns = (
    ['unit_id', 'cycle'] +
    [f'operational_setting_{i}' for i in range(1, 4)] +
    [f'sensor_{i}' for i in range(1, 22)]
)

if uploaded_file is not None:

    try:
        if uploaded_file.name.endswith(".txt"):
            df = pd.read_csv(
                uploaded_file,
                sep=r'\s+',
                header=None
            )

            df = df.iloc[:, :26]
            df.columns = columns

        else:
            df = pd.read_csv(uploaded_file)

        missing_columns = [
            col for col in columns
            if col not in df.columns
        ]

        if missing_columns:
            st.error(
                f"Missing required columns: {missing_columns}"
            )

        else:
            st.success("Dataset uploaded successfully!")

            st.write("### Dataset Preview")
            st.dataframe(df.head())

            if st.button(
                "Predict Remaining Useful Life",
                type="primary"
            ):

                with st.spinner("Analyzing engine data..."):

                    results = predict_rul(df)

                st.success("Predictions completed!")

                col1, col2, col3 = st.columns(3)

                col1.metric(
                    "Engines Analyzed",
                    len(results)
                )

                col2.metric(
                    "Average RUL",
                    f"{results['Predicted_RUL'].mean():.1f} cycles"
                )

                col3.metric(
                    "Minimum RUL",
                    f"{results['Predicted_RUL'].min():.1f} cycles"
                )

                st.write("### Engine RUL Predictions")

                st.dataframe(
                    results,
                    use_container_width=True
                )

                fig = px.bar(
                    results,
                    x="unit_id",
                    y="Predicted_RUL",
                    title="Remaining Useful Life by Engine",
                    labels={
                        "unit_id": "Engine ID",
                        "Predicted_RUL": "Predicted RUL (Cycles)"
                    }
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

                csv = results.to_csv(
                    index=False
                ).encode("utf-8")

                st.download_button(
                    "Download Predictions",
                    data=csv,
                    file_name="MachineGuard_Predictions.csv",
                    mime="text/csv"
                )

    except Exception as e:
        st.error(f"Prediction Error: {e}")

else:
    st.info("Upload a NASA C-MAPSS dataset to get started.")
