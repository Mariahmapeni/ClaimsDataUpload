import streamlit as st
import pandas as pd
from sqlalchemy import create_engine, text

# ------------------------
# Database connection
# ------------------------
host = "localhost"
user = "postgres"
password = "ICOON"
port = "5433"
database_name = "CLAIMSDATA"
schema_name = "ALLCLAIMS"
table_name = "allclaims_gfs_gcl"

engine = create_engine(f"postgresql://{user}:{password}@{host}:{port}/{database_name}")

# ------------------------
# Create schema & table if they don't exist
# ------------------------
with engine.connect() as conn:
    # Create schema
    conn.execute(text(f'CREATE SCHEMA IF NOT EXISTS "{schema_name}";'))

    # Create table
    conn.execute(text(f'''
    CREATE TABLE IF NOT EXISTS "{schema_name}"."{table_name}" (
        DATE DATE,
        "SUB-CONTRACT-NAME" TEXT,
        "SUB-CONTRACT-REF" TEXT,
        "BENEFIT-EVENT" TEXT,
        "BENEFIT-EVENT-DATE" DATE,
        "PARTY-REF" TEXT,
        "BENEFICIARY-REF" TEXT,
        "DEATH-LOCATION" TEXT,
        "GENDER" TEXT,
        "GENDER-MAIN" TEXT,
        "ID-NUMBER-MAIN" TEXT,
        "BENEFICIARY-ID-NUMBER" TEXT,
        "BANK-ACCOUNT-NUMBER" TEXT,
        "CELL-PHONE-BENEFICIARY" TEXT,
        "BANK-NAME" TEXT,
        "CARD-NUMBER" TEXT,
        "CONTRACT-ID" TEXT,
        "CONTRACT-GROUP-NAME" TEXT,
        "CONTRACT-VERSION" TEXT,
        "PARTY-NOTIFICATION-DATE" DATE,
        "CLAIM-STATUS-DESCRIPTION" TEXT,
        "BENEFICIARY-NAME" TEXT,
        "BIRTH-DATE" DATE,
        "INCIDENT-PARTY-NAME" TEXT,
        "INCIDENCE-CAUSE" TEXT,
        "PAYMENT-METHOD" TEXT,
        "CLAIM-INITIATOR" TEXT,
        "CLAIM-REF" TEXT,
        "DATE-OF-CLAIM-PROCESS" DATE,
        "CLAIM-AUTHORISER" TEXT,
        "DATE-OF-CLAIM-AUTHORISED" DATE,
        "GROUP-SCHEME-NAME" TEXT,
        "GROUP-SCHEME-ID" TEXT,
        "RELEVANT" TEXT,
        "AGENT-CONTRACT-ID" TEXT,
        "AGENT" TEXT,
        "PRE-BEN-DUE" NUMERIC,
        "BEN-DUE" NUMERIC,
        "BEN-DUE-COUNT" INTEGER,
        "BEN-REC" NUMERIC
    );
    '''))

# ------------------------
# Streamlit UI
# ------------------------
st.title("📤 Upload Claims Data to PostgreSQL")

uploaded_file = st.file_uploader("Choose a CSV or Excel file", type=["csv", "xlsx"])

if uploaded_file is not None:
    # Load file
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

    st.subheader("Preview of Uploaded Data")
    st.dataframe(df.head())

    if st.button("Upload to Database"):
        try:
            # Insert data into PostgreSQL table
            df.to_sql(table_name, engine, schema=schema_name, if_exists="append", index=False)
            st.success(f"✅ Data uploaded successfully into {schema_name}.{table_name}!")
        except Exception as e:
            st.error(f"❌ Error: {e}")
