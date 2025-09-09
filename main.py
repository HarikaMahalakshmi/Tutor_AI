import streamlit as st
import google.generativeai as genai
import config

# Title of Streamlit App
st.title("Data Science Tutor App :")

# User query field
user_prompt = st.text_input("Enter Query:", placeholder="Type query here...")

# Button to generate the answer
btn_click = st.button("Generate Answer")

# Read API key from config
key = config.key

if key:
    try:
        # Initialize with API key
        genai.configure(api_key=key)

        # System instructions
        sys_prompt = """
        You are a helpful AI tutor for data science.
        Students will ask you doubts related to various topics in Data Science.
        You are expected to reply in as much detail as possible.
        Make sure to take examples while explaining the concepts.
        In case a student asks any question outside the data science scope,
        politely decline and tell them to ask questions within the data science domain only.
        """

        if btn_click:
            if user_prompt.strip():
                try:
                    # Use Gemini model
                    model = genai.GenerativeModel("gemini-1.5-flash")
                    response = model.generate_content(sys_prompt + "\n\n" + user_prompt)

                    if response.text:
                        st.write(response.text)
                    else:
                        st.warning("No response generated. Please try again with a different query.")
                except Exception as e:
                    st.error(f"Error generating content: {str(e)}")
            else:
                st.warning("Please enter a valid query.")
    except Exception as e:
        st.error(f"API initialization failed: {str(e)}")
else:
    st.error("API key is not available or invalid.")
