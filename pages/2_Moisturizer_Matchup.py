# Lab 3: API data page
# TODO: Rename this file to fit your page. Keep the number at the front, since it sets the
#       page's order in the sidebar (for example, 2_Pokedex.py).
#
# This page shows data from your API, processed with your own Python code. No AI on this page.
# It should have:
#   - at least 2 meaningful user inputs (for example st.selectbox, st.text_input, st.slider)
#   - at least 2 dynamic visuals that change based on the user's input: charts, displays of
#     images, or other visualizations (see the example website for examples!)

import csv 
import random
import streamlit as st

def show_comparison(pair):
    labels = ["Moisturizer A", "Moisturizer B"]
    price_a = float(pair[0]["Price"])
    price_b = float(pair[1]["Price"])
    st.write(f"Price difference: ${abs(price_a - price_b):.2f}")
    st.bar_chart(
        {
            "Selected moisturizer": labels,
            "Price ($)": [price_a, price_b],
        },
        x="Selected moisturizer",
        y="Price ($)",
    )

    def ingredient_set(product):
        names = product["Ingredients"].split(",")
        return {name.strip().lower() for name in names if name.strip()}

    ingredients_a = ingredient_set(pair[0])
    ingredients_b = ingredient_set(pair[1])
    shared = ingredients_a & ingredients_b

    st.subheader("Which ingredients do these two moisturizers share?")
    st.bar_chart(
        {
            "Selected pair": ["Only in A", "In both", "Only in B"],
            "Ingredient count": [
                len(ingredients_a - ingredients_b),
                len(shared),
                len(ingredients_b - ingredients_a),
            ],
        },
        x="Selected pair",
        y="Ingredient count",
    )

    if shared:
        st.write("Shared ingredients: " + ", ".join(sorted(shared)))
    else:
        st.write("No ingredient names matched between these two lists.")
        
st.title("Moisturizer Matchup")

skin_type = st.selectbox(
    "Which skin type are you shopping for?",
    ["Combination", "Dry", "Normal", "Oily", "Sensitive"]
)

budget = st.number_input("What is your budget in dollars?", min_value=0, value=25)

matching_products = []
within_budget = []
over_budget = []

with open("cosmetics.csv", encoding="utf-8-sig", newline="") as file:
    for product in csv.DictReader(file):
        if product["Label"] == "Moisturizer" and product[skin_type] == "1":
            matching_products.append(product)

            if float(product["Price"]) <= budget:
                within_budget.append(product)
            else:
                over_budget.append(product)

st.write("Matching moisturizers:", len(matching_products))
st.write("At or below your budget:", len(within_budget))
st.write("Above your budget:", len(over_budget))

with st.expander("Compare two moisturizers of your choice"):
    if len(matching_products) < 2:
        st.info("Choose a skin type with at least two matching moisturizers.")
    else:
        def product_label(index):
            product = matching_products[index]
            return f"{product['Brand']} — {product['Name']}"

        options = range(len(matching_products))
        first = st.selectbox("Moisturizer A", options, format_func=product_label)

        remaining = [index for index in options if index != first]
        second = st.selectbox("Moisturizer B", remaining, format_func=product_label)

        first_product = matching_products[first]
        second_product = matching_products[second]
        st.write(f"Moisturizer A: ${float(first_product['Price']):.2f}")
        st.write(f"Moisturizer B: ${float(second_product['Price']):.2f}")
        show_comparison([first_product, second_product])

if not matching_products:
    st.info("No moisturizers match this skin type. Try another skin type.")
    st.stop()

if not within_budget:
    st.info("All matching moisturizers are above your budget. Try raising your budget to play.")
    st.stop()

if not over_budget:
    st.info("All matching moisturizers are within your budget. Try lowering your budget to play.")
    st.stop()

st.subheader("Which moisturizer costs more?")

filters = (skin_type, budget)
new_round = st.button("Pick a new pair")

if new_round or st.session_state.get("round_filters") != filters:
    pair = [random.choice(within_budget), random.choice(over_budget)]
    random.shuffle(pair)
    st.session_state["pair"] = pair
    st.session_state["round_filters"] = filters
    st.session_state["guess"] = None

labels = ["Moisturizer A", "Moisturizer B"]
pair = st.session_state["pair"]

for index, product in enumerate(pair):
    clues = product["Ingredients"].split(",")[:5]
    st.write(f"**{labels[index]}**")
    st.write(", ".join(clue.strip() for clue in clues))

guess = st.radio("My guess is:", labels, index=None, key="guess")

if guess is not None:
    for index, product in enumerate(pair):
        price = float(product["Price"])
        st.write(f"{labels[index]} was {product['Brand']} {product['Name']} — ${price:.2f}")
        if price > budget:
            correct_answer = labels[index]

    if guess == correct_answer:
        st.success("You guessed correctly!")
    else:
        st.info(f"{correct_answer} was the more expensive moisturizer.")
        
    st.subheader("How much more does the splurge cost?")
    show_comparison(pair)
    
