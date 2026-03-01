import psycopg2
import pandas as pd
import streamlit as st

@st.cache_resource
def get_connection():
    return psycopg2.connect(
        host="your_host",         
        port="your_port",          
        database="your_database",  
        user="your_username",      
        password="your_password"   
    )

def run_query(query):
    conn = get_connection()
    return pd.read_sql(query, conn)