import streamlit as st
from app_model.db import connect_db
from app_model.records import get_all_records

st.set_page_config(page_title="Data Dashboard", layout="wide")

conn = connect_db()

st.title("Data Dashboard")

if not st.session_state.get("logged_in", False):
    st.warning("Please log in to view the data.")
    st.stop()
else:
    st.success(f"You are logged in!")

df = get_all_records(conn).dropna(subset=['continent'])

# Side bar filters continents
st.sidebar.header("Filter by Continent")
continents = df['continent'].unique()
selected_continent = st.sidebar.multiselect("Select a continent", options=continents, default=continents)

filtered_df = df[df['continent'].isin(selected_continent)]

#-------summary numbers---------
c1,c2,c3 = st.columns(3)
c1.metric("Total Records", len(filtered_df))
c2.metric("Total Cases", int(filtered_df['cases'].sum()))
c3.metric("Total Deaths", int(filtered_df['deaths'].sum()))

#two graph in two columns
left, right = st.columns(2)
with left:
    st.subheader("Cases by Continent")
    cases_by_continent = filtered_df.groupby('continent')['cases'].sum().reset_index()
    st.bar_chart(cases_by_continent.set_index('continent'))
with right:
    st.subheader("Deaths by Continent")
    deaths_by_continent = filtered_df.groupby('continent')['deaths'].sum().reset_index()
    st.bar_chart(deaths_by_continent.set_index('continent'), color='red')

#------data table---------
with st.expander("View Data Table"):
    st.dataframe(filtered_df)