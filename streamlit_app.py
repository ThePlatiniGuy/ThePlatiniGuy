import streamlit as st

st.title("Platini 🔬")
st.write(
    "Let's start building! For help and inspiration, head over to [docs.streamlit.io](https://docs.streamlit.io/)."
)
import streamlit as st
from streamlit_gsheets import GSheetsConnection
import pandas as pd

# --- UI Setup ---
st.set_page_config(page_title="Platini", page_icon="🧫")
st.title("Platini Lab Manager 🧫")
st.subheader("Log Cell Passage")

# --- Connect Database ---
# This uses the secret you just saved to talk to Google Sheets
conn = st.connection("gsheets", type=GSheetsConnection)

# --- The Form ---
cell_line = st.selectbox(
    "Select Cell Line", 
    ["Mesenchymal Stem Cells (MSC)", "MRC-5", "Enterococcus"]
)
passage_num = st.number_input("Passage Number", min_value=1, step=1)
notes = st.text_input("Observations (e.g., morphology, drips, etc.)")

# --- The Logic ---
if st.button("Save to Database"):
    try:
        # 1. Download the current spreadsheet data
        existing_data = conn.read(worksheet="Passage_Logs", usecols=[0, 1, 2])
        existing_data = existing_data.dropna(how="all") # Clean up any empty rows
        
        # 2. Package the new data you just typed in
        new_row = pd.DataFrame([{
            "Cell Line": cell_line,
            "Passage": passage_num,
            "Notes": notes
        }])
        
        # 3. Stick them together and push back to Google Sheets
        updated_data = pd.concat([existing_data, new_row], ignore_index=True)
        conn.update(worksheet="Passage_Logs", data=updated_data)
        
        # 4. Celebrate!
        st.success(f"Successfully logged {cell_line} at P{passage_num}! 🎉")
        st.balloons() 
        
    except Exception as e:
        st.error(f"Oops, something went wrong: {e}")
