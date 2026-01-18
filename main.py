#pip install streamlit 
import streamlit as st
from ai_engine import generate_restaurant_name_and_items

st.set_page_config(page_title="Restaurant AI")

st.title("Restaurant Name Generator")

cuisine = st.sidebar.selectbox(
    "Pick a Cuisine",
    ("Indian", "Italian", "Mexican", "American", "Arabic")
)

if cuisine:
    with st.spinner("Generating..."):
        response = generate_restaurant_name_and_items(cuisine)

    st.header(response["restaurant_name"])

    menu_items = response["menu_items"].split(",")

    st.subheader("Menu Items")
    for item in menu_items:
        st.write("-", item.strip())
