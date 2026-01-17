"""Streamlit application for Stock Picker Agent."""

import os
import streamlit as st
from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv

from stock_picker_agent.crew import StockPicker

# Load environment variables
load_dotenv(override=True)

# Page configuration
st.set_page_config(
    page_title="Stock Picker Agent",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS for professional UI
st.markdown(
    """
<style>
    /* Main container styling */
    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }
    
    /* Title styling */
    h1 {
        color: #1f77b4;
        text-align: center;
        margin-bottom: 1rem;
    }
    
    /* Subtitle styling */
    h3 {
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    
    /* Chat message styling */
    .stChatMessage {
        padding: 1rem;
        border-radius: 10px;
        margin-bottom: 1rem;
    }
    
    /* Input area styling */
    .stTextInput > div > div > input {
        border-radius: 10px;
        padding: 0.75rem;
    }
    
    /* Button styling */
    .stButton > button {
        width: 100%;
        border-radius: 10px;
        padding: 0.75rem;
        font-weight: 600;
        background-color: #1f77b4;
        color: white;
    }
    
    .stButton > button:hover {
        background-color: #1565a0;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Status box styling */
    .status-box {
        padding: 1rem;
        border-radius: 10px;
        margin: 1rem 0;
    }
    
    .status-success {
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        color: #155724;
    }
    
    .status-error {
        background-color: #f8d7da;
        border: 1px solid #f5c6cb;
        color: #721c24;
    }
    
    .status-info {
        background-color: #d1ecf1;
        border: 1px solid #bee5eb;
        color: #0c5460;
    }
</style>
""",
    unsafe_allow_html=True,
)


@st.cache_resource
def initialize_crew(memory_dir: str, output_dir: str) -> StockPicker:
    """Initialize the Stock Picker crew (cached)."""
    return StockPicker(memory_dir=memory_dir, output_dir=output_dir)


def check_environment():
    """Check if required environment variables are set."""
    required_vars = {
        "OPENAI_API_KEY": os.getenv("OPENAI_API_KEY"),
        "SERPER_API_KEY": os.getenv("SERPER_API_KEY"),
    }
    optional_vars = {
        "PUSHOVER_USER": os.getenv("PUSHOVER_USER"),
        "PUSHOVER_TOKEN": os.getenv("PUSHOVER_TOKEN"),
    }

    missing_required = [k for k, v in required_vars.items() if not v]
    missing_optional = [k for k, v in optional_vars.items() if not v]

    return missing_required, missing_optional, required_vars


def main():
    """Main application function."""
    st.title("📈 Stock Picker Agent")
    st.markdown("### AI-powered investment research and stock selection")

    # Sidebar configuration
    with st.sidebar:
        st.header("⚙️ Configuration")

        # Sector input
        sector = st.text_input(
            "Sector",
            value=os.getenv("DEFAULT_SECTOR", "Technology"),
            help="The sector to search for trending companies (e.g., Technology, Healthcare, Finance)",
        )

        # Memory and output directories
        memory_dir = st.text_input(
            "Memory Directory",
            value="./memory",
            help="Directory for storing agent memory",
        )

        output_dir = st.text_input(
            "Output Directory",
            value="./output",
            help="Directory for storing output files",
        )

        st.divider()

        # Environment check
        st.header("🔐 Environment Check")
        missing_required, missing_optional, env_vars = check_environment()

        if missing_required:
            st.error("⚠️ Missing Required Variables:")
            for var in missing_required:
                st.error(f"  - {var}")
        else:
            st.success("✅ All required variables set")

        if missing_optional:
            st.warning("ℹ️ Optional Variables Not Set:")
            for var in missing_optional:
                st.warning(f"  - {var}")
            st.info("Push notifications will be skipped if not configured")

        st.divider()

        # Instructions
        st.markdown(
            """
        ### 📋 How It Works
        
        1. **Find Trending Companies**: The agent searches for companies trending in the news
        2. **Research Companies**: Detailed financial analysis of each company
        3. **Pick Best Stock**: The agent selects the best investment opportunity
        
        ### 🔧 Configuration
        
        Set the following environment variables:
        
        **Required:**
        - `OPENAI_API_KEY` - Your OpenAI API key
        - `SERPER_API_KEY` - Your Serper API key for web search
        
        **Optional:**
        - `PUSHOVER_USER` - Pushover user key for notifications
        - `PUSHOVER_TOKEN` - Pushover token for notifications
        - `DEFAULT_SECTOR` - Default sector to search (default: Technology)
        """
        )

    # Check environment before proceeding
    missing_required, _, _ = check_environment()
    if missing_required:
        st.error(
            f"❌ Please set the required environment variables: {', '.join(missing_required)}"
        )
        st.info("You can set them in the `.env` file or as environment variables.")
        return

    # Initialize crew
    try:
        crew = initialize_crew(memory_dir=memory_dir, output_dir=output_dir)
    except Exception as e:
        st.error(f"Error initializing crew: {e}")
        st.info("Please check your configuration and try again.")
        return

    # Main content area
    st.header("🚀 Run Stock Analysis")

    # Input form
    with st.form("stock_picker_form"):
        col1, col2 = st.columns(2)

        with col1:
            sector_input = st.text_input(
                "Sector to Analyze",
                value=sector,
                help="Enter the sector you want to analyze (e.g., Technology, Healthcare)",
            )

        with col2:
            st.write("")  # Spacing
            submit_button = st.form_submit_button(
                "🔍 Start Analysis", use_container_width=True
            )

        if submit_button:
            if not sector_input.strip():
                st.error("Please enter a sector to analyze")
            else:
                # Show progress
                progress_bar = st.progress(0)
                status_text = st.empty()

                try:
                    status_text.info("🔄 Initializing agents...")
                    progress_bar.progress(10)

                    # Prepare inputs
                    inputs = {
                        "sector": sector_input.strip(),
                        "current_date": str(datetime.now()),
                    }

                    status_text.info("🔍 Finding trending companies...")
                    progress_bar.progress(30)

                    # Run the crew
                    with st.spinner("Running stock analysis... This may take a few minutes."):
                        result = crew.crew().kickoff(inputs=inputs)
                        progress_bar.progress(100)

                    # Display results
                    st.success("✅ Analysis Complete!")
                    status_text.empty()

                    st.header("📊 Analysis Results")
                    st.markdown("### Final Decision")

                    # Display the raw result
                    with st.expander("View Full Report", expanded=True):
                        st.markdown(result.raw)

                    # Show output files
                    output_path = Path(output_dir)
                    if output_path.exists():
                        st.header("📁 Generated Files")
                        files = list(output_path.glob("*"))
                        if files:
                            for file in files:
                                if file.is_file():
                                    st.write(f"📄 {file.name}")
                                    # Show content for text files
                                    if file.suffix in [".md", ".txt", ".json"]:
                                        with st.expander(f"View {file.name}"):
                                            if file.suffix == ".json":
                                                import json

                                                try:
                                                    content = json.loads(file.read_text())
                                                    st.json(content)
                                                except:
                                                    st.text(file.read_text())
                                            else:
                                                st.text(file.read_text())

                except Exception as e:
                    st.error(f"❌ Error during analysis: {e}")
                    st.exception(e)
                    progress_bar.empty()
                    status_text.empty()

    # History section
    if Path(output_dir).exists():
        output_files = list(Path(output_dir).glob("*.md"))
        if output_files:
            st.divider()
            st.header("📚 Previous Analyses")
            for file in sorted(output_files, key=lambda x: x.stat().st_mtime, reverse=True)[
                :5
            ]:
                with st.expander(f"📄 {file.name} ({file.stat().st_mtime})"):
                    st.text(file.read_text()[:500] + "..." if len(file.read_text()) > 500 else file.read_text())


if __name__ == "__main__":
    main()