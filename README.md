# Restaurent_Name_Generator
STEP 1 — Go to project folder
cd ~/GenAIProjects/Restaurent_Name_Generator

STEP 2 — Create clean virtual environment 
python3 -m venv venv
source venv/bin/activate


Upgrade pip:

pip install --upgrade pip

STEP 3 — Install everything needed
pip install streamlit langchain-groq langchain-core groq

STEP 4 — Set API key 
export GROQ_API_KEY="gsk_XXXXXXXXXXXX"

STEP 5 — Run Streamlit locally
streamlit run main.py
