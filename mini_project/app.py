
import streamlit as st
import pandas as pd
from groq import Groq

# Streamlit page configuration
st.set_page_config(
    page_title="Inventory Reorder Advisor",
    page_icon="📦",
    layout="wide"
)

# Groq API connection
client = Groq(
    api_key=st.secrets["GROQ_API_KEY"]
)


# AI email generation function
def generate_supplier_email(supplier_name):
    prompt = f"""
    Write a professional purchase request email for:
    {supplier_name}

    Mention that we would like to reorder products.
    Do not invent product names, quantities, prices or costs.
    Do not include a product list.
    Return only the greeting, introduction and closing.
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.3,
        max_tokens=300
    )

    return response.choices[0].message.content


# Application heading
st.title("📦 Inventory Reorder Advisor")

st.write(
    "Upload your inventory CSV file to analyse stock levels."
)


# CSV upload
uploaded_file = st.file_uploader(
    "Choose your inventory CSV file",
    type=["csv"]
)


if uploaded_file is not None:

    try:
        df = pd.read_csv(uploaded_file)

        # Required columns
        required_columns = [
            "sku",
            "product_name",
            "supplier",
            "stock_on_hand",
            "avg_daily_sales",
            "lead_time_days",
            "unit_cost"
        ]

        missing_columns = [
            col for col in required_columns
            if col not in df.columns
        ]

        if missing_columns:
            st.error(f"Missing columns: {missing_columns}")

        elif df.empty:
            st.warning("The uploaded CSV file is empty.")

        else:

            # Validate numeric columns
            numeric_columns = [
                "stock_on_hand",
                "avg_daily_sales",
                "lead_time_days",
                "unit_cost"
            ]

            for col in numeric_columns:
                df[col] = pd.to_numeric(
                    df[col], errors="coerce"
                )

            if df[numeric_columns].isna().any().any():
                st.error(
                    "Some inventory rows contain missing or "
                    "invalid numeric values. Please correct the CSV."
                )

            elif (df["avg_daily_sales"] < 0).any():
                st.error("Average daily sales cannot be negative.")

            elif (df["lead_time_days"] < 0).any():
                st.error("Lead time cannot be negative.")

            elif (df["unit_cost"] < 0).any():
                st.error("Unit cost cannot be negative.")

            else:

                st.success(
                    "CSV uploaded and validated successfully!"
                )

                # Inventory preview
                st.subheader("📋 Inventory Data Preview")
                st.dataframe(df)

                # Calculate days of stock remaining
                df["days_of_stock_left"] = (
                    df["stock_on_hand"]
                    / df["avg_daily_sales"].replace(
                        0, float("nan")
                    )
                )

                st.subheader("📊 Days of Stock Remaining")
                st.dataframe(df)

                # Reorder decision
                df["needs_reorder"] = (
                    (
                        df["avg_daily_sales"] > 0
                    )
                    & (
                        df["days_of_stock_left"]
                        < df["lead_time_days"]
                    )
                ) | (
                    (
                        df["avg_daily_sales"] == 0
                    )
                    & (
                        df["stock_on_hand"] <= 0
                    )
                )

                # SKU001 debug check
                st.write("SKU002 Debug Check")

                st.dataframe(
                    df[df["sku"] == "SKU002"][
                        [
                            "sku",
                            "stock_on_hand",
                            "avg_daily_sales",
                            "days_of_stock_left",
                            "lead_time_days",
                            "needs_reorder"
                        ]
                    ]
                )

                # Reorder status
                st.subheader("🚦 Reorder Status")

                st.dataframe(
                    df[
                        [
                            "sku",
                            "product_name",
                            "days_of_stock_left",
                            "lead_time_days",
                            "needs_reorder"
                        ]
                    ]
                )

                # Filter products requiring reorder
                reorder_df = df[
                    df["needs_reorder"]
                ].copy()

                st.subheader("🚨 Products Requiring Reorder")

                if not reorder_df.empty:
                    st.dataframe(reorder_df)
                else:
                    st.success(
                        "No products currently need reordering."
                    )

                # Calculate reorder quantity
                reorder_df["reorder_quantity"] = (
                    reorder_df["avg_daily_sales"]
                    * reorder_df["lead_time_days"]
                ) - reorder_df["stock_on_hand"]

                reorder_df["reorder_quantity"] = (
                    reorder_df["reorder_quantity"]
                    .clip(lower=0)
                    .apply(lambda x: int(-(-x // 1)))
                )

                st.subheader("📦 Suggested Reorder Quantities")

                st.dataframe(
                    reorder_df[
                        [
                            "sku",
                            "product_name",
                            "supplier",
                            "stock_on_hand",
                            "reorder_quantity"
                        ]
                    ]
                )

                # Calculate reorder cost
                reorder_df["reorder_cost"] = (
                    reorder_df["reorder_quantity"]
                    * reorder_df["unit_cost"]
                ).round(2)

                st.subheader("💰 Estimated Reorder Cost")

                st.dataframe(
                    reorder_df[
                        [
                            "sku",
                            "product_name",
                            "supplier",
                            "reorder_quantity",
                            "unit_cost",
                            "reorder_cost"
                        ]
                    ]
                )

                # Total reorder cost
                total_cost = reorder_df["reorder_cost"].sum()

                st.metric(
                    "Total Estimated Reorder Cost",
                    f"₹{total_cost:,.2f}"
                )

                # Supplier-wise summary
                st.subheader("🏭 Supplier-wise Reorder Summary")

                supplier_summary = (
                    reorder_df.groupby("supplier")
                    .agg(
                        products_to_reorder=("sku", "count"),
                        total_reorder_quantity=(
                            "reorder_quantity", "sum"
                        ),
                        total_reorder_cost=(
                            "reorder_cost", "sum"
                        )
                    )
                    .reset_index()
                )

                st.dataframe(supplier_summary)

                # AI-generated supplier emails
                st.subheader("✉️ AI-Generated Supplier Emails")

                if st.button("Generate Supplier Emails"):

                    if not reorder_df.empty:

                        for supplier in reorder_df[
                            "supplier"
                        ].dropna().unique():

                            try:
                                email_body = generate_supplier_email(
                                    supplier
                                )

                                st.markdown(f"### {supplier}")

                                st.write(
                                    f"**Subject:** Purchase Reorder "
                                    f"Request - {supplier}"
                                )

                                st.write(email_body)

                                st.write("**Products to reorder:**")

                                supplier_products = reorder_df[
                                    reorder_df["supplier"] == supplier
                                ][
                                    [
                                        "sku",
                                        "product_name",
                                        "reorder_quantity",
                                        "unit_cost",
                                        "reorder_cost"
                                    ]
                                ]

                                st.dataframe(
                                    supplier_products,
                                    use_container_width=True
                                )

                            except Exception as e:
                                st.error(
                                    f"Could not generate email for "
                                    f"{supplier}: {e}"
                                )

                    else:
                        st.info(
                            "No products require reordering."
                        )

                # Download report
                st.subheader("📥 Download Reorder Report")

                csv_data = (
                    reorder_df.round(2)
                    .to_csv(index=False)
                    .encode("utf-8")
                )

                st.download_button(
                    label="Download Reorder List",
                    data=csv_data,
                    file_name="reorder_report.csv",
                    mime="text/csv"
                )

    except Exception as e:
        st.error(f"Unable to process the CSV file: {e}")


# Groq connection test
if st.button("Test Groq Connection"):

    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {
                    "role": "user",
                    "content": "Reply with: Groq connection successful"
                }
            ],
            max_tokens=50
        )

        st.success(response.choices[0].message.content)

    except Exception as e:
        st.error(f"Groq connection failed: {e}")
