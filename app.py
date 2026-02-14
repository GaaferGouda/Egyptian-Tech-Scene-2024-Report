import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import re
from scipy import stats

# Page configuration
st.set_page_config(page_title="Software Engineer Salary Analysis", layout="wide")
sns.set_style("whitegrid")

# --- DATA PROCESSING FUNCTIONS ---

def parse_salary(salary):
    """
    Clean and convert salary strings (e.g., '$68K - $94K') to numerical values.
    Logic extracted from Software_Engineer_Salaries_Full_EDA.ipynb
    """
    if pd.isna(salary):
        return np.nan, np.nan
    
    # Remove text like (Glassdoor est.) or (Employer est.)
    salary = re.sub(r'\(.*?\)', '', str(salary)).strip()
    
    # Extract numbers followed by 'K'
    match = re.findall(r"\$?(\d+)K", salary)
    if len(match) == 2:
        # Convert K to actual thousands
        return int(match[0]) * 1000, int(match[1]) * 1000
    else:
        return np.nan, np.nan

@st.cache_data
def load_and_preprocess(file):
    df = pd.read_csv(file)
    
    # 1. Basic Cleaning
    df = df.drop_duplicates()
    df = df.dropna(subset=["Salary"])
    
    # 2. Salary Parsing
    parsed = df["Salary"].apply(lambda x: pd.Series(parse_salary(x)))
    df["salary_min"] = parsed[0]
    df["salary_max"] = parsed[1]
    
    # Drop rows where parsing failed
    df = df.dropna(subset=["salary_min", "salary_max"])
    
    # 3. Feature Engineering
    df["salary_mid"] = (df["salary_min"] + df["salary_max"]) / 2
    df["salary_range"] = df["salary_max"] - df["salary_min"]
    
    return df

# --- MAIN APP UI ---

st.title(" Software Engineer Salary EDA")
st.markdown("""
This app replicates the Exploratory Data Analysis from the uploaded Jupyter Notebook.
Upload your CSV file to get started.
""")

# Sidebar for file upload
uploaded_file = st.sidebar.file_uploader("Upload 'Software Engineer Salaries.csv'", type="csv")

if uploaded_file is not None:
    # Process Data
    df = load_and_preprocess(uploaded_file)
    
    # Sidebar Metrics
    st.sidebar.header("Quick Stats")
    st.sidebar.metric("Total Listings", f"{len(df)}")
    st.sidebar.metric("Mean Salary", f"${df['salary_mid'].mean():,.0f}")
    st.sidebar.metric("Median Salary", f"${df['salary_mid'].median():,.0f}")

    # Tabs for different sections of the notebook
    tab_dist, tab_corr, tab_data = st.tabs(["Salary Distribution", "Company Analysis", "Raw Data"])

    with tab_dist:
        st.header("Univariate Analysis: Salary")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Distribution Histogram")
            fig, ax = plt.subplots()
            sns.histplot(df["salary_mid"], bins=30, kde=True, color='skyblue', ax=ax)
            ax.set_title("Salary Midpoint Distribution")
            ax.set_xlabel("Salary ($)")
            st.pyplot(fig)
            
        with col2:
            st.subheader("Outlier Detection (Boxplot)")
            fig, ax = plt.subplots()
            sns.boxplot(x=df["salary_mid"], color='lightgreen', ax=ax)
            ax.set_title("Salary Midpoint Boxplot")
            st.pyplot(fig)

        st.subheader("Descriptive Statistics")
        st.write(df["salary_mid"].describe())

    with tab_corr:
        st.header("Bivariate Analysis: Salary vs Company Score")
        
        # Filter for rows with company scores
        df_clean = df.dropna(subset=["Company Score"])
        
        if not df_clean.empty:
            fig, ax = plt.subplots(figsize=(10, 6))
            sns.scatterplot(data=df_clean, x="Company Score", y="salary_mid", alpha=0.6, ax=ax)
            sns.regplot(data=df_clean, x="Company Score", y="salary_mid", scatter=False, color='red', ax=ax)
            ax.set_title("Correlation: Company Rating vs. Salary")
            st.pyplot(fig)
            
            corr_val = df_clean["Company Score"].corr(df_clean["salary_mid"])
            st.info(f"**Correlation Coefficient:** {corr_val:.4f}")
            st.write("A correlation close to 0 suggests that company ratings have very little impact on salary offerings in this dataset.")
        else:
            st.warning("No valid Company Scores found to perform correlation.")

    with tab_data:
        st.header("Cleaned Dataset View")
        st.write("Showing the first 100 rows of the processed data:")
        st.dataframe(df.head(100))
        
        # Download button for cleaned data
        csv = df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="Download Cleaned CSV",
            data=csv,
            file_name="cleaned_software_engineer_salaries.csv",
            mime="text/csv",
        )

else:
    st.info(" Please upload the 'Software Engineer Salaries.csv' file in the sidebar to visualize results.")