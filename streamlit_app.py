import os
import time
from typing import Literal
import streamlit as st
import google.generativeai as genai
import agentops
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure Gemini API
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Initialize AgentOps
agentops.init(os.getenv("AGENTOPS_API_KEY"))

# Set page configuration
st.set_page_config(
    page_title="Summarizer Agent",
    page_icon="",
    layout="centered",
    menu_items={
        'Get Help': None,
        'Report a bug': None,
        'About': None
    }
)

# Hide Streamlit default elements (deploy button and menu)
hide_streamlit_style = """
    <style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .stDeployButton {display: none;}
    
    /* Pulsing green animation for quota indicator */
    @keyframes pulse {
        0% { opacity: 1; }
        50% { opacity: 0.6; }
        100% { opacity: 1; }
    }
    .quota-indicator {
        animation: pulse 2s ease-in-out infinite;
        color: #00ff00;
        font-size: 24px;
    }
    </style>
"""
st.markdown(hide_streamlit_style, unsafe_allow_html=True)

def summarize_text(text):
    """
    Summarize the given text using Gemini API
    """
    if not text.strip():
        return "Input text cannot be empty.", 0
    
    start_time = time.time()
    
    try:
        # Create Gemini model
        model = genai.GenerativeModel('gemini-flash-latest')
        
        # Generate summary
        prompt = f"Summarize the following text clearly and concisely:\n\n{text}"
        response = model.generate_content(prompt)
        
        summary = response.text
        latency = time.time() - start_time
        
        return summary, latency
    
    except Exception as e:
        return f"Error occurred: {str(e)}", 0

# Initialize session state
if 'summary_generated' not in st.session_state:
    st.session_state.summary_generated = False
if 'last_summary' not in st.session_state:
    st.session_state.last_summary = None
if 'last_input' not in st.session_state:
    st.session_state.last_input = None
if 'last_latency' not in st.session_state:
    st.session_state.last_latency = 0
if 'input_text' not in st.session_state:
    st.session_state.input_text = ""
if 'clear_trigger' not in st.session_state:
    st.session_state.clear_trigger = 0

# Main UIˀ
st.title("Summarizing Agent")
st.markdown("---")

# Text input area
st.subheader("Enter Text to Summarize: ")
user_input = st.text_area(
    "Input Text",
    value=st.session_state.input_text,
    height=200,
    placeholder="Paste or type the text you want to summarize here...",
    label_visibility="collapsed",
    key=f"text_input_{st.session_state.clear_trigger}"
)

# Create three columns for buttons
col1, col2, col3 = st.columns([1, 1, 1])

with col1:
    # Change button text based on state
    if st.session_state.summary_generated:
        button_text = "Summarized"
    else:
        button_text = "Summarize"
    
    submit_button = st.button(
        button_text,
        use_container_width=True,
        disabled=st.session_state.summary_generated
    )

with col2:
    reload_button = st.button("Reload", use_container_width=True)

with col3:
    clear_input_button = st.button("Clear Input", use_container_width=True)

# Handle clear input button FIRST - only clears the input field (works anytime)
if clear_input_button:
    st.session_state.input_text = ""  # Clear only the input text
    st.session_state.clear_trigger += 1  # Force widget to recreate
    st.rerun()

# Handle reload button - clears output and re-enables Summarize (keeps input)
if reload_button:
    st.session_state.summary_generated = False
    st.session_state.last_summary = None
    st.session_state.last_input = None
    st.session_state.last_latency = 0
    # Don't clear input_text - keep the user's input
    st.rerun()

# Handle submit button or Enter key
if submit_button and user_input:
    # Show "Summarizing..." status
    status_placeholder = st.empty()
    status_placeholder.info("⏳ Summarizing...")
    
    summary, latency = summarize_text(user_input)
    
    # Clear the status message
    status_placeholder.empty()
    
    # Store in session state
    st.session_state.summary_generated = True
    st.session_state.last_summary = summary
    st.session_state.last_input = user_input
    st.session_state.last_latency = latency
    st.rerun()

# Display results if summary was generated
if st.session_state.summary_generated and st.session_state.last_summary:
    summary = st.session_state.last_summary
    user_input = st.session_state.last_input
    latency = st.session_state.last_latency
    
    # Display results
    st.markdown("---")
    
    if "Error occurred" in summary:
        st.error(summary)
    else:
            st.success("Summary generated successfully!")
            
            # Create tabs for organized display
            tab1, tab2 = st.tabs(["Summary", "Details"])
            
            with tab1:
                st.subheader("Summary Output")
                st.write(summary)
            
            with tab2:
                # Add custom CSS for smaller fonts in Details tab
                st.markdown("""
                    <style>
                    [data-testid="stMetricValue"] {
                        font-size: 20px;
                    }
                    [data-testid="stMetricLabel"] {
                        font-size: 14px;
                    }
                    </style>
                """, unsafe_allow_html=True)
                
                st.subheader("Request & Response Details")
                
                # Input section
                with st.expander("Input Text", expanded=False):
                    st.text_area("Original Input", user_input, height=150, disabled=True, key="input_display")
                
                # Output section
                with st.expander("Output Summary", expanded=True):
                    st.text_area("Generated Summary", summary, height=150, disabled=True, key="output_display")
                
                # Metrics
                st.markdown("### Performance Metrics")
                col1, col2, col3, col4 = st.columns(4)
                with col1:
                    st.metric("Latency", f"{latency:.3f}s")
                with col2:
                    st.metric("Input Length", f"{len(user_input)} chars")
                with col3:
                    st.metric("Output Length", f"{len(summary)} chars")
                with col4:
                    compression_ratio = (1 - len(summary) / len(user_input)) * 100 if len(user_input) > 0 else 0
                    st.metric("Compression", f"{compression_ratio:.1f}%")
                
                # Metadata displayed horizontally
                st.markdown("### Model Information")
                meta_col1, meta_col2, meta_col3 = st.columns(3)
                with meta_col1:
                    st.metric("Model: ", "gemini-flash-latest")
                with meta_col2:
                    st.metric("API Version: ", "v1beta")
                with meta_col3:
                    st.metric("Provider: ", "Google Gemini")
                
                # Custom metadata displayed horizontally
                st.markdown("### Custom Metadata")
                custom_col1, custom_col2, custom_col3, custom_col4 = st.columns(4)
                with custom_col1:
                    st.metric("Input Words", len(user_input.split()))
                with custom_col2:
                    st.metric("Output Words", len(summary.split()))
                with custom_col3:
                    st.metric("Chars Saved", len(user_input) - len(summary))
                with custom_col4:
                    agentops_status: Literal['Enabled', 'Disabled'] = "Enabled" if os.getenv("AGENTOPS_API_KEY") else "Disabled"
                    st.metric("AgentOps", agentops_status)

elif submit_button and not user_input:
    st.warning("⚠️ Please enter some text to summarize.")


