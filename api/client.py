import requests
import streamlit as st

def get_diet_plan(query):
    url = "http://localhost:8000/diet/invoke"
    response = requests.post(url, json={"input": {"topic": query}})
    if response.ok:
        return response.json().get("output", "No response")
    return f"Error {response.status_code}: {response.text}"

def get_movies(query):
    url = "http://localhost:8000/movies/invoke"
    response = requests.post(url, json={"input": {"topic": query}})
    if response.ok:
        return response.json().get("output", "No response")
    return f"Error {response.status_code}: {response.text}"

if __name__ == "__main__":
    st.title("CHATBOT")
    input_text = st.text_input("Enter your query:")
    input_text2 = st.text_input("Enter your query2:")
    if input_text:
        response = get_diet_plan(input_text)
        st.write(response)
    if input_text2:
        response = get_movies(input_text2)
        st.write(response)