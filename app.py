import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from chat_ai import generate_summary
import os



# -----------------------------
# Page Config
# -----------------------------
st.set_page_config(
    page_title="Groq Topic Summarizer",
    page_icon="🧠",
    layout="centered"
)

# -----------------------------
# Title Section
# -----------------------------
st.title("🧠  Avni ")
st.caption("Generate 4-line bullet summary using Groq + LangChain")


# -----------------------------
# Sidebar Config
# -----------------------------
st.sidebar.header("⚙️ Configuration")
groq_api_key = st.sidebar.text_input(
    "Enter GROQ API Key",
    type="password"
)

temperature = st.sidebar.slider(
    "Temperature",
    min_value=0.0,
    max_value=2.0,
    value=0.8,
    step=0.1
)


# -----------------------------
# Topic Input Section
# -----------------------------
topic = st.text_input(
    "Enter Topic",
    placeholder="Example: Einstein file, Machine Learning, SpaceX"
)




# -----------------------------
# Generate Button
# -----------------------------

if st.button("✨ Generate Summary", use_container_width=True):

    if not groq_api_key:
        st.error("Please enter GROQ API Key ")
    elif not topic:
        st.warning("Please enter the topic")    

    else:
        try:
           with st.spinner("Generating summary..."):
            output = generate_summary(topic, groq_api_key, temperature)

            st.success("✅ Summary Generated")
            st.markdown("### 📄 Output")
            st.markdown(output)
        except Exception as e:
            st.error(f"Error :{str(e)}")

# -----------------------------
# Footer
# -----------------------------
st.markdown("---")
st.caption("Built with ❤️ using Streamlit + LangChain + Groq")        
     
     

    