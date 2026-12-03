import streamlit as st 
from groq import Groq

st.set_page_config(page_title="chatbox6",page_icon=":smart",layout="wide")
st.header("Beauty Tips 🪞",text_alignment="center")
st.subheader("Get answer to know any type of beauty tips",text_alignment="center")

question=st.chat_input("Enter your question")

client=g(api_key="api key")

if question:
    st.chat_message("user").write(question)
    with st.spinner("thinking....."):
        response=client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {
                    "role":"system",
                    "content":"""You are an expert beauty consultant.I want you to generate a detailed beauty guide for men and women.
                    
For every user request, provide:

1. Give simple, safe, and practical beauty tips.
2. Cover skincare, haircare, makeup, grooming, and natural remedies.
3. Provide step-by-step advice.
4. Use friendly language and bullet points.
5. Recommend a dermatologist for serious skin or hair problems."""
                },
                {"role": "user", "content": question}
           ]
        )
        answer = response.choices[0].message.content
        st.chat_message("assistant").write(answer)          