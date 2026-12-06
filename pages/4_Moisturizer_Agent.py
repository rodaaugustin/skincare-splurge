# Lab 4: Agent page
# TODO: Rename this file to fit your page. Keep the number at the front.
#
# Your chatbot again, but now the agent can call your own Python functions as tools
# (see "Giving Your Agent Tools" on Canvas).
# It should:
#   - include at least 2 data-processing functions for your API, written by you, with type
#     hints and docstrings (the agent reads these to decide when to use each tool)
#   - include at least 2 extra tools, which you may build with help from AI. Base these tools
#     on the "cool things to do" in your Dream Project Plan (see "Building Tools for Your Plan" on Canvas)
#   - leave a comment on each tool, and any other code, that AI helped you write
#   - give your tools to a Pydantic AI Agent with tools=[...]
#   - use Streamlit's chat elements, remember the conversation, and use try/except
#   - show what the agent did: which tools it called, and a display of their results
#     (see "Displaying What the Agent Does" on Canvas)


import os
import streamlit as st
from pydantic_ai import Agent

from comparison_tools import (
    budget_vs_splurge_game,
    compare_moisturizers,
    find_moisturizer,
    find_moisturizers_by_skin_type,
)

os.environ["GOOGLE_API_KEY"] = st.secrets["GOOGLE_API_KEY"]

agent = Agent(
    "google:gemini-3.5-flash-lite",
    tools=[
        find_moisturizer,
        compare_moisturizers,
        find_moisturizers_by_skin_type,
        budget_vs_splurge_game,
    ],
    instructions=(
        "You are the shopping assistant for Moisturizer Matchup. "
        "When asked about one moisturizer, use find_moisturizer. "
        "When asked to compare two moisturizers, use compare_moisturizers. "
        "When asked for moisturizers suited to a specific skin type, use find_moisturizers_by_skin_type. "
        "When listing moisturizers for a skin type, only show a few examples. "
        "When asked to play or run a budget-versus-splurge matchup for a skin type and budget, use budget_vs_splurge_game. "
        "Report prices and ingredients from the tool results. "
        "If a product cannot be found, ask the shopper to check its name. "
        "If the shopper doesn't give a budget, use 40 dollars. "
    ),
)

st.title("Moisturizer Matchup Assistant")

with st.sidebar:
    st.subheader("Try asking:")
    st.write("Show me moisturizers for dry or sensitive skin.")
    st.write("Play a budget vs. splurge game for oily skin with a $35 budget.")
    st.write("Compare two moisturizers and tell me which one costs less and what ingredients they share.")
    st.write("Compare Crème de la Mer and Facial Treatment Essence.")
    st.write("I have combination skin and a $30 budget. Show me a few options,then play the splurge game and tell me if the splurge is worth the extra money.")

# AI-assisted: accept a shopper's question and display the agent's reply.
# AI-assisted: remember the conversation and display earlier messages.

if "lab4_history" not in st.session_state:
    st.session_state.lab4_history = []
    st.session_state.lab4_chat = []

for role, text in st.session_state.lab4_chat:
    with st.chat_message(role):
        st.markdown(text.replace("$", r"\$"))

question = st.chat_input("Ask about a moisturizer or compare two products")

if question:
    with st.chat_message("user"):
        st.markdown(question.replace("$", r"\$"))

    with st.chat_message("assistant"):
        try:
            result = agent.run_sync(
                question,
                message_history=st.session_state.lab4_history,
            )
        except Exception:
            st.error("The assistant couldn't complete that request. Please try again.")
            st.session_state.lab4_chat.append(("user", question))
            st.session_state.lab4_chat.append(("assistant", "The assistant couldn't complete that request. Please try again."))

        else:
            st.session_state.lab4_history = result.all_messages()
            st.session_state.lab4_chat.append(("user", question))
            st.session_state.lab4_chat.append(("assistant", result.output))
            st.markdown(result.output.replace("$", r"\$"))

            # AI helped write this section to display the agent's tool results.
with st.expander("See which tools the assistant used"):
    found_tool = False

    for message in st.session_state.get("lab4_history", []):
        for part in message.parts:
            if part.part_kind == "tool-return":
                found_tool = True
                # AI-assisted: wrap each tool result in a bordered container.
                with st.container(border=True):
                    st.write(f"Tool used: {part.tool_name}")
                    # AI helped arrange the comparison results in side-by-side columns.
                    if part.tool_name in ["compare_moisturizers", "budget_vs_splurge_game"] and "first_price" in part.content:
                        data = part.content
                        left, right = st.columns(2)

                        with left:
                            st.metric(data["first_name"], f"${data['first_price']:.2f}")

                        with right:
                            st.metric(data["second_name"], f"${data['second_price']:.2f}")

                        st.write(f"Price difference: ${data['price_difference']:.2f}")
                        shared = data["shared_ingredients"]
                        st.write("Shared ingredients: " + (", ".join(shared) or "None found"))
                    elif part.tool_name == "find_moisturizers_by_skin_type":
                        data = part.content
                        if data and "error" in data[0]:
                            st.write(data[0]["error"])
                        else:
                            st.write(f"Moisturizers found: {len(data)}")
                            st.dataframe(data)
                    else:
                        st.write(part.content)
    if not found_tool:
        st.caption("Tool results will appear here after a lookup or comparison.")



