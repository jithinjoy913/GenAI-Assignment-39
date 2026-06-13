# Assignment 39: GenAI Application Cloud Deployment Workflows

**Submitted by:** JITHIN JOY  
**Application Type:** Multi-Task Developer AI Assistant  
**Framework:** LangChain Expression Language (LCEL)  
**Cloud Execution Backends:** Streamlit Community Cloud & Hugging Face Spaces  
**Inference Provider:** Groq Cloud Architecture (Llama-3.3-70b-specdec Engine)

---

## Live Application Deployment URLs
- **Streamlit Community Cloud Link:** `https://genai-assignment-39-hfb3tibeuuchjxguqs76xw.streamlit.app/`
- **Hugging Face Spaces Deployment Link:** `https://huggingface.co/spaces/jithinjoy42383/GenAI-Assignment-39`

---

## Project Evolution & Architectural Migration
In **Assignment 38**, this application was successfully engineered to execute locally using an on-premise Ollama pipeline running on a secondary partition (`D:\OllamaModels`). 

To complete **Assignment 39**, the application architecture was modernized into a local-to-cloud hybrid layer:
1. **Frontend Layer:** Built using Streamlit, pushed to GitHub, and dynamically provisioned across global public container infrastructure.
2. **Framework Layer:** Managed using LangChain Expression Language (LCEL) pipelines (`chain = prompt_template | llm`).
3. **Backend Engine Layer:** Migrated from a local server to cloud-hosted acceleration infrastructure via the **Groq API**, ensuring lightning-fast execution without runtime host resource limits.

---

## Deployment Platform Comparison Matrix

| Feature / Metric | Streamlit Community Cloud | Hugging Face Spaces |
| :--- | :--- | :--- |
| **Primary Integration** | Direct continuous integration with GitHub repos. | Standalone Git remote system or manual drag-and-drop file upload. |
| **UI Presentation** | Clean, distraction-free application layout. | Embedded application frame wrapped inside Hugging Face branding. |
| **Hardware Capabilities** | Standard shared CPU tier (optimized for basic web routing). | Free CPU tier with seamless options to upgrade to premium Nvidia GPUs. |
| **Best Used For** | Rapid prototyping, business dashboards, and quick engineering validation. | AI community portfolios, custom Docker builds, and complex model hosting. |

### Architectural Insights & Takeaways
- **Streamlit Cloud** is highly superior for developer speed. Changes made to the GitHub repository automatically trigger instant rebuilds and push updates live in seconds.
- **Hugging Face Spaces** provides exceptional framework flexibility (supporting Gradio, Streamlit, and custom Docker containers) and keeps your application directly adjacent to global open-source model weights and datasets.

---

## Step-by-Step Local Deployment Guide
If you wish to test this code locally instead of using the live production links above:

1. Clone this repository to your workstation.
2. Install the necessary Python packages:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the application layer:
  ```Bash
  streamlit run app.py
  ```
