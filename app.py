import streamlit as st

# 1. Page Configuration for a Premium Look
st.set_page_config(
    page_title="Aethelgard | Smart Notes Generator",
    page_icon="✍️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. Injecting Classic, Elegant Styling (Custom CSS)
st.markdown("""
    <style>
    /* Styling the main container for an editorial feel */
    .main .block-container {
        padding-top: 3rem;
        padding-bottom: 5rem;
        max-width: 900px;
    }
    h1 {
        font-family: 'Georgia', serif;
        color: #1A2E40; /* Deep Navy */
        font-size: 3rem !important;
        font-weight: 400;
        letter-spacing: -1px;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    .subtitle {
        font-family: 'Helvetica Neue', sans-serif;
        color: #666;
        text-align: center;
        font-size: 1.1rem;
        margin-bottom: 3rem;
        text-transform: uppercase;
        letter-spacing: 2px;
    }
    /* Premium input card styling */
    div.stTextArea textarea, div.stTextInput input {
        background-color: #FAFAFA;
        border: 1px solid #E0E0E0 !important;
        border-radius: 4px !important;
        font-family: 'Georgia', serif;
    }
    /* Classic Button Styling */
    div.stButton > button {
        background-color: #1A2E40 !important;
        color: white !important;
        border-radius: 4px !important;
        padding: 0.6rem 2rem !important;
        font-family: 'Helvetica Neue', sans-serif;
        letter-spacing: 1px;
        border: none !important;
        transition: all 0.3s ease;
    }
    div.stButton > button:hover {
        background-color: #2C4A66 !important;
        box-shadow: 0 4px 12px rgba(0,0,0,0.1);
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown("<h1>A E T H E L G A R D</h1>", unsafe_allow_html=True)
st.markdown("<p class='subtitle'>Smart Notes Generator Engine</p>", unsafe_allow_html=True)

# 3. Module 1: Input Selection (Premium Tabs)
input_method = st.tabs(["🎥 YouTube Link", "🎙️ Lecture Audio", "📄 PDF Upload", "✍️ Plain Text"])

with input_method[0]:
    youtube_url = st.text_input("Paste YouTube Tutorial URL", placeholder="https://www.youtube.com/watch?v=...")

with input_method[1]:
    audio_file = st.file_uploader("Upload Lecture Audio", type=["mp3", "wav", "m4a"])

with input_method[2]:
    pdf_file = st.file_uploader("Upload Document / PDF", type=["pdf"])

with input_method[3]:
    raw_text = st.text_area("Paste Transcript / Text directly", height=200, placeholder="Type or paste your study material here...")

# Process Button
st.markdown("<br>", unsafe_allow_html=True)
if st.button("GENERATE STRUCTURED NOTES", use_container_width=True):
    st.info("Processing pipeline initiated...")