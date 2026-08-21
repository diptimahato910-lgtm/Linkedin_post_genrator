import streamlit as st
from few_shot import FewShotPosts
from post_generator import generate_post


# ============================================================
# OPTIONS
# ============================================================

length_options = ["Short", "Medium", "Long"]
language_options = ["English", "Hinglish"]


# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="LinkedIn Post Generator",
    page_icon="📝",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# CUSTOM LIGHT BLUE + DARK BLUE THEME
# ============================================================

st.markdown("""
<style>

    /* =====================================================
       GLOBAL APP
       ===================================================== */

    .stApp {
        background: #EAF6FF;
        color: #0B1F3A;
    }

    .main .block-container {
        max-width: 1200px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }


    /* =====================================================
       SIDEBAR
       ===================================================== */

    [data-testid="stSidebar"] {
        background: linear-gradient(
            180deg,
            #082B4C 0%,
            #0B3D63 50%,
            #0E527F 100%
        );
    }

    [data-testid="stSidebar"] * {
        color: white !important;
    }

    [data-testid="stSidebar"] hr {
        border-color: rgba(255,255,255,0.25);
    }

    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {
        color: white !important;
    }


    /* =====================================================
       TITLE
       ===================================================== */

    h1 {
        color: #082B4C !important;
        font-weight: 800 !important;
        font-size: 2.5rem !important;
        letter-spacing: -1px;
    }

    h2 {
        color: #0B3D63 !important;
    }

    h3 {
        color: #0B4F7C !important;
    }

    .stCaption {
        color: #52708D !important;
    }


    /* =====================================================
       SIDEBAR SELECT BOX
       ===================================================== */

    div[data-baseweb="select"] > div {
        background-color: white !important;
        border: 1px solid #A8D8F5 !important;
        border-radius: 10px !important;
    }

    div[data-baseweb="select"] span {
        color: #172B4D !important;
    }


    /* =====================================================
       BUTTONS
       ===================================================== */

    .stButton > button {
        width: 100%;
        background: #1677B8;
        color: white !important;
        border: none;
        border-radius: 10px;
        padding: 0.65rem 1rem;
        font-weight: 600;
        font-size: 14px;
        transition: all 0.2s ease;
    }

    .stButton > button:hover {
        background: #0B4F7C;
        color: white !important;
        transform: translateY(-1px);
        box-shadow: 0 5px 15px rgba(11,79,124,0.25);
    }

    /* Generate button */
    button[kind="primary"] {
        background: linear-gradient(
            90deg,
            #1683C4,
            #0B4F7C
        ) !important;
        color: white !important;
    }

    button[kind="primary"]:hover {
        background: linear-gradient(
            90deg,
            #0B4F7C,
            #082B4C
        ) !important;
    }


    /* =====================================================
       TEXT AREA
       ===================================================== */

    textarea {
        background-color: white !important;
        color: #172B4D !important;
        border: 1px solid #A8D8F5 !important;
        border-radius: 12px !important;
        font-size: 15px !important;
        line-height: 1.6 !important;
        padding: 15px !important;
    }

    textarea:focus {
        border: 2px solid #1683C4 !important;
        box-shadow: 0 0 0 2px rgba(22,131,196,0.12) !important;
    }


    /* =====================================================
       METRIC CARDS
       ===================================================== */

    div[data-testid="stMetric"] {
        background: white;
        border: 1px solid #C5E5F7;
        border-radius: 14px;
        padding: 18px;
        box-shadow: 0 4px 12px rgba(11,42,74,0.06);
        transition: all 0.2s ease;
    }

    div[data-testid="stMetric"]:hover {
        transform: translateY(-2px);
        box-shadow: 0 7px 18px rgba(11,42,74,0.10);
    }

    div[data-testid="stMetricLabel"] {
        color: #52708D !important;
        font-weight: 600;
    }

    div[data-testid="stMetricValue"] {
        color: #0B2A4A !important;
        font-weight: 700;
    }


    /* =====================================================
       DOWNLOAD BUTTON
       ===================================================== */

    .stDownloadButton > button {
        width: 100%;
        background: white !important;
        color: #0B4F7C !important;
        border: 2px solid #1683C4 !important;
        border-radius: 10px !important;
        font-weight: 600 !important;
        padding: 0.65rem 1rem !important;
    }

    .stDownloadButton > button:hover {
        background: #DFF2FF !important;
        color: #082B4C !important;
        border-color: #0B4F7C !important;
    }


    /* =====================================================
       CODE / COPY BOX
       ===================================================== */

    .stCodeBlock {
        border-radius: 12px !important;
        border: 1px solid #B9DFF4 !important;
    }


    /* =====================================================
       EXPANDER / HISTORY
       ===================================================== */

    div[data-testid="stExpander"] {
        background: white;
        border: 1px solid #B9DFF4;
        border-radius: 12px;
        margin-bottom: 10px;
    }

    div[data-testid="stExpander"] p {
        color: #172B4D !important;
    }


    /* =====================================================
       INFO BOX
       ===================================================== */

    div[data-testid="stAlert"] {
        border-radius: 12px;
        border: 1px solid #A8D8F5;
    }


    /* =====================================================
       RADIO BUTTONS
       ===================================================== */

    div[role="radiogroup"] label {
        color: white !important;
    }


    /* =====================================================
       SLIDER
       ===================================================== */

    div[data-testid="stSlider"] {
        padding-top: 5px;
        padding-bottom: 5px;
    }


    /* =====================================================
       DIVIDERS
       ===================================================== */

    hr {
        border-color: #C5E5F7 !important;
    }


    /* =====================================================
       SMALL POLISH
       ===================================================== */

    [data-testid="stVerticalBlock"] {
        gap: 0.8rem;
    }

</style>
""", unsafe_allow_html=True)


# ============================================================
# SESSION STATE
# ============================================================

def init_session_state():

    if "history" not in st.session_state:
        st.session_state.history = []

    if "current_post" not in st.session_state:
        st.session_state.current_post = None


# ============================================================
# MAIN APPLICATION
# ============================================================

def main():

    init_session_state()

    # --------------------------------------------------------
    # HEADER
    # --------------------------------------------------------

    st.title("📝 LinkedIn Post Generator")

    st.caption(
        "Pick a topic, tone, and length — get a ready-to-post draft "
        "styled on your own writing."
    )

    # --------------------------------------------------------
    # LOAD FEW SHOT POSTS
    # --------------------------------------------------------

    fs = FewShotPosts()

    tags = sorted(list(fs.unique_tags))


    # ========================================================
    # SIDEBAR
    # ========================================================

    with st.sidebar:

        st.header("⚙️ Settings")

        st.markdown(
            "Customize your LinkedIn post below."
        )

        st.divider()

        # Topic
        selected_tag = st.selectbox(
            "📌 Topic",
            options=tags
        )

        # Length
        selected_length = st.select_slider(
            "📏 Length",
            options=length_options,
            value="Medium"
        )

        # Language
        selected_language = st.radio(
            "🌐 Language",
            options=language_options,
            horizontal=True
        )

        st.divider()

        # Generate button
        generate_clicked = st.button(
            "✨ Generate Post",
            use_container_width=True,
            type="primary"
        )

        # Regenerate button
        regenerate_clicked = st.button(
            "🔁 Regenerate",
            use_container_width=True,
            disabled=st.session_state.current_post is None
        )

        st.divider()

        st.caption(
            f"📚 {len(tags)} topics available from your saved posts."
        )


    # ========================================================
    # GENERATE / REGENERATE
    # ========================================================

    if generate_clicked or regenerate_clicked:

        with st.spinner("✍️ Writing your post..."):

            post = generate_post(
                selected_length,
                selected_language,
                selected_tag
            )

        st.session_state.current_post = {
            "text": post,
            "tag": selected_tag,
            "length": selected_length,
            "language": selected_language,
        }

        st.session_state.history.insert(
            0,
            st.session_state.current_post
        )


    # ========================================================
    # MAIN OUTPUT AREA
    # ========================================================

    if st.session_state.current_post:

        current = st.session_state.current_post

        st.subheader("📄 Generated Post")

        # ----------------------------------------------------
        # METRICS
        # ----------------------------------------------------

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "📌 Topic",
            current["tag"]
        )

        col2.metric(
            "📏 Length",
            current["length"]
        )

        col3.metric(
            "🌐 Language",
            current["language"]
        )


        st.write("")


        # ----------------------------------------------------
        # EDITABLE POST
        # ----------------------------------------------------

        edited_post = st.text_area(
            "✏️ Your post (editable)",
            value=current["text"],
            height=300
        )


        # ----------------------------------------------------
        # WORD / LINE COUNT
        # ----------------------------------------------------

        word_count = len(edited_post.split())

        line_count = len(
            edited_post.strip().split("\n")
        )

        st.caption(
            f"📊 {word_count} words  ·  {line_count} lines"
        )


        # ----------------------------------------------------
        # DOWNLOAD + COPY
        # ----------------------------------------------------

        col_a, col_b = st.columns(2)

        with col_a:

            st.download_button(
                "⬇️ Download as .txt",
                data=edited_post,
                file_name="linkedin_post.txt",
                mime="text/plain",
                use_container_width=True
            )

        with col_b:

            st.markdown(
                "📋 **Copy your post**"
            )

            st.code(
                edited_post,
                language=None
            )

            st.caption(
                "👆 Click the copy icon in the top-right "
                "of the box above to copy."
            )


    else:

        st.info(
            "👈 Choose your settings in the sidebar "
            "and click **✨ Generate Post** to get started."
        )


    # ========================================================
    # HISTORY
    # ========================================================

    if len(st.session_state.history) > 1:

        st.divider()

        st.subheader("🕘 Post History")

        for i, item in enumerate(
            st.session_state.history[1:],
            start=1
        ):

            with st.expander(
                f"📌 {item['tag']}  ·  "
                f"{item['length']}  ·  "
                f"{item['language']}"
            ):

                st.write(item["text"])


# ============================================================
# RUN APPLICATION
# ============================================================

if __name__ == "__main__":
    main()