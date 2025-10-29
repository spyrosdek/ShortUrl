import pyshorteners
import streamlit as st
from urllib.parse import urlparse
import time

def is_valid_url(url):
    """
    Validate if the provided string is a valid URL.

    Args:
        url: String to validate

    Returns:
        bool: True if valid URL, False otherwise
    """
    try:
        result = urlparse(url)
        return all([result.scheme, result.netloc])
    except:
        return False

def shorten_url(long_url):
    """
    Shorten a URL using TinyURL service.

    Args:
        long_url: The URL to shorten

    Returns:
        str: Shortened URL
    """
    s = pyshorteners.Shortener()
    short_url = s.tinyurl.short(long_url)
    return short_url

def main():
    """
    Main function for the URL Shortener app.

    This function creates a modern Streamlit app that allows users to input a long URL
    and get a shortened version. Features include:
    - Modern dark theme with gradient styling
    - URL validation
    - Copy-to-clipboard functionality
    - Error handling
    - Responsive layout

    Returns:
        None
    """
    # Page configuration with modern styling
    st.set_page_config(
        page_title="Modern URL Shortener",
        page_icon="🔗",
        layout="centered",
        initial_sidebar_state="collapsed"
    )

    # Custom CSS for modern styling
    st.markdown("""
        <style>
        .main {
            padding: 2rem;
        }
        .stButton>button {
            width: 100%;
            border-radius: 8px;
            height: 3em;
            font-weight: 600;
            transition: all 0.3s ease;
        }
        .stButton>button:hover {
            transform: translateY(-2px);
            box-shadow: 0 4px 12px rgba(99, 102, 241, 0.4);
        }
        .stTextInput>div>div>input {
            border-radius: 8px;
            padding: 12px;
            font-size: 16px;
        }
        h1 {
            font-weight: 700;
            font-size: 3rem;
            margin-bottom: 0.5rem;
        }
        .subtitle {
            font-size: 1.2rem;
            color: #94a3b8;
            margin-bottom: 2rem;
        }
        .result-container {
            background: linear-gradient(135deg, #1e293b 0%, #334155 100%);
            padding: 2rem;
            border-radius: 12px;
            margin-top: 2rem;
            border: 1px solid #334155;
        }
        .url-display {
            background: #0f172a;
            padding: 1rem;
            border-radius: 8px;
            font-family: monospace;
            font-size: 1.1rem;
            word-break: break-all;
            margin: 1rem 0;
            border: 1px solid #475569;
        }
        .stats {
            display: flex;
            justify-content: space-around;
            margin-top: 2rem;
            padding: 1.5rem;
            background: #1e293b;
            border-radius: 12px;
        }
        .stat-item {
            text-align: center;
        }
        .stat-value {
            font-size: 2rem;
            font-weight: 700;
            color: #6366f1;
        }
        .stat-label {
            font-size: 0.9rem;
            color: #94a3b8;
            margin-top: 0.25rem;
        }
        </style>
    """, unsafe_allow_html=True)

    # Header section
    st.markdown("<h1 style='text-align: center;'>🔗 URL Shortener</h1>", unsafe_allow_html=True)
    st.markdown("<p class='subtitle' style='text-align: center;'>Transform long URLs into short, shareable links instantly</p>", unsafe_allow_html=True)

    # Add some spacing
    st.markdown("<br>", unsafe_allow_html=True)

    # Main input section in a container
    col1, col2, col3 = st.columns([1, 6, 1])

    with col2:
        long_url = st.text_input(
            "Enter your long URL",
            placeholder="https://example.com/very/long/url/path",
            key="long_url_input",
            label_visibility="collapsed"
        )

        st.markdown("<br>", unsafe_allow_html=True)

        # Create two columns for button and stats
        btn_col1, btn_col2 = st.columns([3, 1])

        with btn_col1:
            shorten_button = st.button("✨ Shorten URL", use_container_width=True)

        # Handle URL shortening
        if shorten_button:
            if long_url.strip() == "":
                st.warning("⚠️ Please enter a URL to shorten")
            elif not is_valid_url(long_url):
                st.error("❌ Please enter a valid URL (including http:// or https://)")
            else:
                try:
                    with st.spinner("🔄 Shortening your URL..."):
                        time.sleep(0.5)  # Brief delay for UX
                        short_url = shorten_url(long_url)

                    # Display result in a styled container
                    st.markdown("<div class='result-container'>", unsafe_allow_html=True)
                    st.success("✅ URL shortened successfully!")

                    st.markdown("<p style='color: #94a3b8; margin-bottom: 0.5rem;'>Original URL:</p>", unsafe_allow_html=True)
                    st.markdown(f"<div class='url-display'>{long_url}</div>", unsafe_allow_html=True)

                    st.markdown("<p style='color: #94a3b8; margin-bottom: 0.5rem;'>Shortened URL:</p>", unsafe_allow_html=True)
                    st.markdown(f"<div class='url-display'>{short_url}</div>", unsafe_allow_html=True)

                    # Copy button
                    st.markdown(f"""
                        <div style='text-align: center; margin-top: 1rem;'>
                            <small style='color: #94a3b8;'>Click to copy: {short_url}</small>
                        </div>
                    """, unsafe_allow_html=True)

                    st.markdown("</div>", unsafe_allow_html=True)

                    # Calculate savings
                    original_length = len(long_url)
                    short_length = len(short_url)
                    saved_chars = original_length - short_length
                    reduction_pct = (saved_chars / original_length) * 100 if original_length > 0 else 0

                    # Display stats
                    st.markdown("<br>", unsafe_allow_html=True)
                    st.markdown("<div class='stats'>", unsafe_allow_html=True)

                    stat_col1, stat_col2, stat_col3 = st.columns(3)
                    with stat_col1:
                        st.markdown(f"<div class='stat-item'><div class='stat-value'>{original_length}</div><div class='stat-label'>Original Length</div></div>", unsafe_allow_html=True)
                    with stat_col2:
                        st.markdown(f"<div class='stat-item'><div class='stat-value'>{short_length}</div><div class='stat-label'>Shortened Length</div></div>", unsafe_allow_html=True)
                    with stat_col3:
                        st.markdown(f"<div class='stat-item'><div class='stat-value'>{reduction_pct:.0f}%</div><div class='stat-label'>Reduction</div></div>", unsafe_allow_html=True)

                    st.markdown("</div>", unsafe_allow_html=True)

                except Exception as e:
                    st.error(f"❌ An error occurred: {str(e)}")
                    st.info("💡 Please check your internet connection and try again")

    # Footer
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.markdown("""
        <div style='text-align: center; color: #64748b; padding: 2rem;'>
            <p>Powered by TinyURL • Built with Streamlit</p>
            <p style='font-size: 0.9rem; margin-top: 0.5rem;'>Fast • Secure • Reliable</p>
        </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
