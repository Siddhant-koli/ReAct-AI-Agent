
# ReAct-Based AI Agent using LangChain

# Step 1: Import Libraries

import ast
import operator
import streamlit as st

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_ollama import ChatOllama


# Step 2: Create Calculator Tool

@tool
def calculator(expression: str) -> str:
    """Perform mathematical calculations using arithmetic expressions."""

    allowed_operators = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.Mod: operator.mod,
        ast.USub: operator.neg,
        ast.UAdd: operator.pos
    }

    def evaluate(node):

        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value

        elif isinstance(node, ast.BinOp) and type(node.op) in allowed_operators:

            left = evaluate(node.left)
            right = evaluate(node.right)

            if isinstance(node.op, ast.Pow) and abs(right) > 10:
                raise ValueError("Exponent too large")

            result = allowed_operators[type(node.op)](left, right)

            if abs(result) > 1e100:
                raise ValueError("Result too large")

            return result

        elif isinstance(node, ast.UnaryOp) and type(node.op) in allowed_operators:
            return allowed_operators[type(node.op)](evaluate(node.operand))

        else:
            raise ValueError("Invalid expression")

    try:
        tree = ast.parse(expression, mode="eval")
        return str(evaluate(tree.body))

    except Exception as e:
        return f"Calculation error: {e}"


# Step 3: Initialize Qwen 2.5 Model

model = ChatOllama(
    model="qwen2.5:3b",
    temperature=0
)


# Step 4: Create System Prompt

system_prompt = """
You are an intelligent ReAct-based AI assistant.

Your task is to solve user queries using reasoning and tools.

Instructions:
1. Understand the user's question.
2. Break complex questions into smaller steps.
3. Use the calculator tool for mathematical calculations.
4. Use calculator results instead of guessing.
5. Explain the solution clearly.
6. Provide the final answer in simple English.
"""


# Step 5: Create Calculator Agent

agent = create_agent(
    model=model,
    tools=[calculator],
    system_prompt=system_prompt
)


# Step 6: Process User Queries

def process_query(user_query):

    response = agent.invoke({
        "messages": [
            {"role": "user", "content": user_query}
        ]
    })

    return response["messages"]


# Step 7: Create Streamlit Interface

st.set_page_config(
    page_title="ReAct AI Agent",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 ReAct-Based AI Agent")

st.write(
    "Ask questions and solve multi-step reasoning "
    "problems using Qwen 2.5 and LangChain."
)

st.markdown("---")

user_query = st.text_area(
    "Enter your query:",
    placeholder="Example: Calculate the total price of 5 items costing Rs. 250 each with a 10% discount."
)

if st.button("Solve Query"):

    if user_query.strip():

        with st.spinner("AI Agent is processing your query..."):

            try:
                messages = process_query(user_query)

                st.subheader("Agent Execution")

                for message in messages:

                    if message.type == "ai":

                        for tool_call in message.tool_calls:
                            st.info("Calculator Tool Called")
                            st.code(tool_call["args"])

                    elif message.type == "tool":

                        st.success("Calculator Result")
                        st.write(message.content)

                st.markdown("---")

                st.subheader("Final Answer")
                st.write(messages[-1].content)

            except Exception as e:
                st.error(f"Error: {e}")

    else:
        st.warning("Please enter a query.")
