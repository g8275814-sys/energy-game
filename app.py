import streamlit as st
import pandas as pd

st.title("⚡ Energy Saver Game")

name = st.text_input("Enter your name")

st.header("Daily Energy Saving Actions")

lights = st.checkbox("Turned off unused lights")
fan = st.checkbox("Used fan instead of AC")
charger = st.checkbox("Removed charger after use")

points = 0

if lights:
    points += 10
if fan:
    points += 20
if charger:
    points += 10

st.subheader("Your Points")
st.write(points)

if st.button("Submit"):
    data = {"Name":[name], "Points":[points]}
    df = pd.DataFrame(data)
    df.to_csv("users.csv", mode="a", header=False, index=False)
    st.success("Points saved successfully!")