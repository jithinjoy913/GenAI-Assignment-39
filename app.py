import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

st.set_page_config(page_title="Developer AI Assistant", layout="wide")

st.title("Developer AI Coding Assistant")
st.caption("Assignment 39: Live Cloud Deployment Workflow")

st.sidebar.header("Engine Configuration")
api_key = st.sidebar.text_input(
    "Enter your Groq API Key", 
    type="password", 
    help="Get a free API key from console.groq.com to power this cloud instance."
)

st.sidebar.markdown("---")
st.sidebar.info(
    "**Deployment Info:** This application runs on a local-to-cloud hybrid layer "
    "using LangChain Expression Language (LCEL) and is deployed on public cloud infrastructure."
)

task = st.selectbox(
    "Select a Software Engineering Task",
    ["Generate Code", "Explain Code", "Debug/Refactor", "Optimize Code"]
)

user_prompt = st.text_area("Enter your prompt or paste code snippet here:", height=180)

task_system_instructions = {
    "Generate Code": "You are an expert software developer. Generate clean, efficient, well-documented code based on the user's request. Return ONLY the code block and a tiny summary explanation.",
    "Explain Code": "You are a technical instructor. Break down the provided code snippet step-by-step. Explain its logic, time complexity, and data handling structures clearly.",
    "Debug/Refactor": "You are a senior code auditor. Identify syntax errors, runtime bugs, or logical flaws in the provided code. Provide the corrected refactored version and explain what was fixed.",
    "Optimize Code": "You are a performance optimization engineer. Analyze the provided code for computational bottlenecks. Rewrite it to improve time/space complexity ($O(n)$ metrics) and explain the optimization strategy."
}

if st.button("Execute Engineering Task", type="primary"):
    if not api_key:
        st.error("Authentication Missing: Please provide a valid Groq API Key in the sidebar configuration to execute live cloud tasks.")
    elif not user_prompt:
        st.warning("Please enter a code prompt or snippet to analyze.")
    else:
        with st.spinner("Streaming response from cloud inference acceleration engine..."):
            try:
                llm = ChatGroq(
                    model="llama-3.3-70b-specdec", 
                    temperature=0.2, 
                    groq_api_key=api_key
                )
                
                prompt_template = ChatPromptTemplate.from_messages([
                    ("system", task_system_instructions[task]),
                    ("human", "{input}")
                ])
                
                chain = prompt_template | llm
                
                response = chain.invoke({"input": user_prompt})
                
                st.success(f"✓ Task Completed Successfully: {task}")
                st.markdown("### Assistant Output:")
                st.write(response.content)
                
            except Exception as e:
                st.error(f"Execution Error: Could not authenticate or process request. Details: {str(e)}")