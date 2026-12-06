import streamlit as st

# Title of App
st.title("Guess the Skincare Splurge")

# Assignment Data
# TODO: Fill out your team number, section, and team members

st.header("CS 1301")
st.subheader("Team 57, Web Development - Section A")
st.subheader("Roda Augustin, Manal A Omar")

# TODO (optional): Add a group photo to the images folder and show it here, for example:
# st.image("images/group_photo.jpg")


# Introduction
# TODO: Write a quick description for all of your pages in this lab below, in the form:
#       1. **Page Name**: Description
#       2. **Page Name**: Description
#       3. **Page Name**: Coming soon....

st.write("""
If two moisturizers are made for the same skin type, what do you actually get for spending more? 
Guess the Skincare Splurge lets you find out using real data from Sephora moisturizers. 
We're a business major and a biomedical engineering major, so we wanted to look at skincare 
from both the pricing side and the science side. Use the sidebar to the left to move between pages:

1. **Moisturizer Matchup**: Pick your skin type and budget, read the first five ingredients of two mystery moisturizers, and guess which one is the splurge.
                  Then see both brands and prices, and which ingredients they share. You can also choose your own two moisturizers to compare.
                 
2. **Skincare Chat**: Ask GlowGuide, our AI skincare assistant, general questions about ingredients, skin types, and why some products cost more than others.

3. **Moisturizer Agent**: Ask our AI shopping assistant to look up real moisturizer prices, find products for your skin type,
                       compare two moisturizers, or play a budget-vs-splurge matchup, using our Sephora data.

""")



