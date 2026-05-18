import streamlit as st
import pandas as pd

st.set_page_config(page_title="Data Analysis Dashboard", layout="wide")
st.title("Customer Data Dashboard")

@st.cache_data 
def load_data():
    df = pd.read_csv('customer_churn_dataset-training-master.csv') 
    return df

df = load_data()

st.sidebar.header("Filters")

gender = st.sidebar.multiselect("Select Gender:", 
                                options=df['Gender'].unique(), 
                                default=df['Gender'].unique())

subscription = st.sidebar.multiselect("Select Subscription Type:", 
                                      options=df['Subscription Type'].unique(), 
                                      default=df['Subscription Type'].unique())

min_f = int(df['Usage Frequency'].min())
max_f = int(df['Usage Frequency'].max())
usage_range = st.sidebar.slider("Select Usage Frequency Range:", min_f, max_f, (min_f, max_f))

contract_options = df['Contract Length'].unique()
contract_select = st.sidebar.multiselect("Select Contract Length:", 
                                         options=contract_options, 
                                         default=contract_options)

filtered_df = df[
    (df['Gender'].isin(gender)) & 
    (df['Subscription Type'].isin(subscription)) &
    (df['Contract Length'].isin(contract_select)) &
    (df['Usage Frequency'] >= usage_range[0]) & 
    (df['Usage Frequency'] <= usage_range[1])
]

col1, col2, col3 ,col4 = st.columns(4)
col1.metric("Total Customers", len(filtered_df))
col2.metric("Avg Age", f"{filtered_df['Age'].mean():.1f}")
col3.metric("Total Spend", f"${filtered_df['Total Spend'].sum():,.0f}")
col4.metric("Avg Total Spend", f"{filtered_df['Total Spend'].mean():.1f}")

st.subheader("Customer Data Table")
st.dataframe(filtered_df)

st.divider() 
st.subheader(" Top 5 Highest Spending Customers")
top_5_spend = filtered_df.sort_values(by='Total Spend', ascending=False).head(5)
st.table(top_5_spend)
 


