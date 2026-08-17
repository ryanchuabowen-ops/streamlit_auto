
import streamlit as st
import pandas as pd
import plotly.express as px

# Dataset
data = {'country': ['Australia', 'Brazil', 'Jamaica', 'China'],
        'value_or_share': [9213456745, 865503632, 142369639, 11794482]}
df = pd.DataFrame(data)

# Streamlit App
st.title('Country Comparison')

# Bar Chart
fig_bar = px.bar(df, x='country', y='value_or_share', title='Value or Share Comparison')
st.plotly_chart(fig_bar)

# Pie Chart
fig_pie = px.pie(df, values='value_or_share', names='country', title='Percentage Distribution')
st.plotly_chart(fig_pie)
