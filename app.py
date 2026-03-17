import pandas as pd
import streamlit as st

# Load data
data = pd.read_csv("students.csv")

st.title("📊 Student Performance Dashboard")

# Show data
st.subheader("Dataset")
st.write(data)

# Calculate average
data['Average'] = data[['Maths', 'Science', 'English']].mean(axis=1)

# Show average
st.subheader("Average Marks")
st.write(data[['Name', 'Average']])

# Bar chart
st.subheader("Marks Comparison")
st.bar_chart(data.set_index('Name')[['Maths', 'Science', 'English']])

# Top performer
top_student = data.loc[data['Average'].idxmax()]
st.success(f"🏆 Top Performer: {top_student['Name']} with {top_student['Average']:.2f} marks")