import streamlit as st

st.title("Plastic Waste Tracker")
st.write("Select the items you used today:")

bottle = st.checkbox("Plastic Water Bottle (+10 pts)")
bag = st.checkbox("Plastic Grocery Bag (+5 pts)")
coffee_cup = st.checkbox("Coffee Cup (+5 pts)")
straw = st.checkbox("Plastic Straw (+2 pts)")

points = 0
if bottle:
    points += 10
if bag:
    points += 5
if coffee_cup:
    points += 5
if straw:
    points += 2

st.write(f"Total points: {points}")