import duckdb
import streamlit as st
import plotly.express as px
DATABASE_FILE = '/Users/hiteshallakki/Documents/my_cost_pipeline/my_pipeline_models/dbt_local.duckdb'


def get_data_from_duckdb(db_file):

    try:
        #connecting to db file 
        conn = duckdb.connect(database = db_file ,read_only = True)

        #2
        query = "SELECT product_category, total_revenue, transaction_count FROM category_revenue_summary ORDER BY total_revenue DESC"

        #3 execute and fetching data into pandas DataFrame

        df = conn.execute(query).fetchdf()

        conn.close()
        return df
    except Exception as e :
        st.error(f"error connecting to or quering DuckDB: {e}")
        st.stop()
        return pd.DataFrame()

st.set_page_config(layout="wide",page_title="Cost-Effective Pipeline Dashboard")


st.title("E-commerce Revenue Analysis")
st.caption(f"Data Source {DATABASE_FILE}")

df_summary = get_data_from_duckdb(DATABASE_FILE)

if not df_summary.empty:
    st.subheader("Total Revenue by Product Category")

    fig = px.bar(
        df_summary,
        x = 'product_category',
        y = 'total_revenue',
        color='product_category',
        title= 'category_performance',
        labels= {'total_revenue':'Total Revenue (USD)','product_category': 'Product Category'},
        hover_data= ['transaction_count']

    )

    #displaying chart in stream lit
    st.plotly_chart(fig,use_container_width= True)

    #display the raw data table
    st.subheader("Modeled Data table")
    st.dataframe(df_summary)
