
import streamlit as st
import pandas as pd
import joblib

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Diamond Intelligence",
    page_icon="💎",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# CUSTOM DESIGN
# ==========================================

st.markdown("""

<style>

/* ==============================
   MAIN WEBSITE THEME
============================== */

.stApp {
    background: linear-gradient(135deg, #071321, #101D30);
    color: #F5F5F5;
}

[data-testid="stSidebar"] {
    background-color: #0B1726;
    border-right: 1px solid #B99A55;
}

h1, h2, h3 {
    color: #D8B96E !important;
}

p, label, span {
    color: #E5E7EB;
}

/* ==============================
   DECORATIVE ELEMENTS
============================== */

.gold-line {
    height: 2px;
    background: linear-gradient(90deg, #9C793A, #E8D49B, #9C793A);
    margin: 18px 0;
}

.hero {
    background: linear-gradient(120deg, #14263C, #203650);
    padding: 32px;
    border-radius: 15px;
    border: 1px solid #B99A55;
    margin-bottom: 25px;
}

.hero-title {
    color: #E5C77B;
    font-size: 38px;
    font-weight: 700;
}

.hero-subtitle {
    color: #D0D7E2;
    font-size: 16px;
}

.result-card {
    background: linear-gradient(120deg, #172B40, #263D54);
    padding: 25px;
    border-radius: 14px;
    border: 1px solid #D8B96E;
    margin-top: 20px;
    text-align: center;
}

.result-label {
    color: #D8B96E;
    font-size: 16px;
}

.result-value {
    color: #FFFFFF;
    font-size: 35px;
    font-weight: bold;
}

.section-card {
    background-color: #132338;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #34475D;
    margin-bottom: 15px;
}

/* ==============================
   BUTTON DESIGN
============================== */

div.stButton > button,
div.stFormSubmitButton > button {
    background: linear-gradient(90deg, #A88745, #D9BD79);
    color: #101827;
    border: none;
    border-radius: 8px;
    font-weight: bold;
    min-height: 45px;
}

div.stButton > button:hover,
div.stFormSubmitButton > button:hover {
    background: #E8D49B;
    color: #101827;
    border: none;
}

/* ==============================
   METRIC DESIGN
============================== */

[data-testid="stMetric"] {
    background-color: #172B40;
    border: 1px solid #34475D;
    padding: 15px;
    border-radius: 10px;
}

/* ==============================
   INFORMATION BOX
============================== */

div[data-testid="stAlert"] {
    background-color: #F1F5F9 !important;
}

div[data-testid="stAlert"] p,
div[data-testid="stAlert"] span,
div[data-testid="stAlert"] div {
    color: #1E293B !important;
    font-weight: 500 !important;
}

/* ==============================
   STREAMLIT HEADER & SIDEBAR
============================== */

/* Keep the header available for navigation */
header[data-testid="stHeader"] {
    display: flex !important;
    visibility: visible !important;
    background: transparent !important;
}

/* Keep sidebar open/close controls visible */
button[data-testid="stSidebarCollapseButton"],
[data-testid="stSidebarCollapsedControl"] {
    display: flex !important;
    visibility: visible !important;
    opacity: 1 !important;
}

/* Hide unnecessary decoration only */
[data-testid="stDecoration"] {
    display: none !important;
}

/* Hide footer and deploy button */
footer {
    visibility: hidden;
}

.stDeployButton {
    display: none;
}

/* ==============================
   MAIN CONTENT SPACING
============================== */

.block-container {
    padding-top: 1.5rem !important;
    padding-bottom: 2rem !important;
    max-width: 1200px;
}

/* ==============================
   RESPONSIVE MOBILE DESIGN
============================== */

@media only screen and (max-width: 768px) {

    .block-container {
        padding-left: 1rem !important;
        padding-right: 1rem !important;
        padding-top: 1rem !important;
    }

    .hero {
        padding: 20px !important;
        border-radius: 12px;
    }

    .hero-title {
        font-size: 27px !important;
    }

    .hero-subtitle {
        font-size: 14px !important;
    }

    .result-value {
        font-size: 28px !important;
    }

    .section-card {
        padding: 14px !important;
    }

    div.stButton > button,
    div.stFormSubmitButton > button {
        width: 100% !important;
        min-height: 48px;
    }

    [data-testid="stMetric"] {
        padding: 10px !important;
    }

    /* Keep sidebar controls accessible on mobile */
    button[data-testid="stSidebarCollapseButton"],
    [data-testid="stSidebarCollapsedControl"] {
        display: flex !important;
        visibility: visible !important;
        opacity: 1 !important;
    }
}

</style>

""", unsafe_allow_html=True)

# ==========================================
# LOAD MODELS
# ==========================================

@st.cache_resource
def load_models():
    model1 = joblib.load("diamond_price_model.pkl")
    model2 = joblib.load("diamond_profit_market_model.pkl")
    return model1, model2

try:
    model1, model2 = load_models()
except Exception as e:
    st.error("Unable to load the trained models.")
    st.exception(e)
    st.stop()

# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.markdown(
    "<h1 style='text-align:center;'>💎 DI</h1>",
    unsafe_allow_html=True
)

st.sidebar.markdown(
    "<p style='text-align:center;color:#D8B96E;'>DIAMOND INTELLIGENCE</p>",
    unsafe_allow_html=True
)

st.sidebar.markdown("---")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Home",
        "Selling Price Prediction",
        "Market Price Prediction",
        "About Project"
    ]
)

st.sidebar.markdown("---")

st.sidebar.caption("AI-Powered Diamond Analytics")
st.sidebar.caption("Machine Learning Project")

# ==========================================
# HERO HEADER
# ==========================================

def show_header(title, subtitle):
    st.markdown(f"""
    <div class="hero">
        <div class="hero-title">{title}</div>
        <div class="hero-subtitle">{subtitle}</div>
    </div>
    """, unsafe_allow_html=True)

# ==========================================
# RESULT DISPLAY
# ==========================================

def show_result(title, prediction):
    st.markdown(f"""
    <div class="result-card">
        <div class="result-label">{title}</div>
        <div class="result-value">${prediction:,.2f}</div>
        <div style="color:#C4CAD3;">Estimated price in USD</div>
    </div>
    """, unsafe_allow_html=True)

# ==========================================
# HOME PAGE
# ==========================================

if page == "Home":

    show_header(
        "💎 Diamond Intelligence",
        "Intelligent pricing insights powered by Machine Learning"
    )

    st.markdown("### Welcome to Diamond Intelligence")

    st.write(
        "An AI-powered application designed to estimate diamond "
        "prices using diamond characteristics and historical "
        "market listing information."
    )

    st.markdown('<div class="gold-line"></div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="section-card">
            <h3>💎 Selling Price Prediction</h3>
            <p>Estimate the listed price of a diamond using its
            carat, cut, color, clarity and physical dimensions.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="section-card">
            <h3>📊 Market Price Prediction</h3>
            <p>Estimate polished diamond listed prices using
            diamond characteristics and certification type.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("### Project Overview")

    c1, c2, c3 = st.columns(3)

    c1.metric("Prediction Models", "02")
    c2.metric("ML Approach", "Regression")
    c3.metric("Application", "Streamlit")

    st.info(
        "Select a prediction module from the sidebar to get started."
    )

# ==========================================
# MODEL 1: SELLING PRICE PREDICTION
# ==========================================

elif page == "Selling Price Prediction":

    show_header(
        "Diamond Selling Price",
        "Estimate the listed price using diamond specifications"
    )

    st.markdown("### Enter Diamond Details")

    with st.form("model1_form"):

        col1, col2 = st.columns(2)

        with col1:
            carat = st.number_input(
                "Carat Weight",
                min_value=0.1,
                value=1.0,
                step=0.1
            )

            cut = st.selectbox(
                "Cut",
                ["Fair", "Good", "Very Good", "Premium", "Ideal"]
            )

            color = st.selectbox(
                "Color",
                ["D", "E", "F", "G", "H", "I", "J"]
            )

            clarity = st.selectbox(
                "Clarity",
                ["I1", "SI2", "SI1", "VS2", "VS1",
                 "VVS2", "VVS1", "IF"]
            )

        with col2:
            depth = st.number_input(
                "Depth %",
                min_value=40.0,
                value=61.0
            )

            table = st.number_input(
                "Table %",
                min_value=40.0,
                value=57.0
            )

            x = st.number_input(
                "Length (X)",
                min_value=0.1,
                value=6.0
            )

            y = st.number_input(
                "Width (Y)",
                min_value=0.1,
                value=6.0
            )

            z = st.number_input(
                "Height (Z)",
                min_value=0.1,
                value=3.7
            )

        submit = st.form_submit_button(
            "💎 Predict Selling Price",
            use_container_width=True
        )

    if submit:

        input_data = pd.DataFrame([{
            "carat": carat,
            "cut": cut,
            "color": color,
            "clarity": clarity,
            "depth": depth,
            "table": table,
            "x": x,
            "y": y,
            "z": z
        }])

        try:
            prediction = model1.predict(input_data)[0]

            show_result(
                "PREDICTED DIAMOND LISTED PRICE",
                prediction
            )

        except Exception as e:
            st.error("Prediction failed.")
            st.exception(e)

# ==========================================
# MODEL 2: MARKET PRICE PREDICTION
# ==========================================

elif page == "Market Price Prediction":

    show_header(
        "Polished Diamond Market Price",
        "Estimate market listed prices using diamond specifications"
    )

    st.markdown("### Enter Polished Diamond Details")

    with st.form("model2_form"):

        col1, col2 = st.columns(2)

        with col1:

            st.markdown("#### Diamond Quality")

            shape = st.selectbox(
                "Shape",
                [
                    "Round", "Pear", "Marquise", "Princess",
                    "Oval", "Heart", "Radiant",
                    "Cushion Modified", "Emerald",
                    "Cushion", "Square Radiant"
                ]
            )

            cut = st.selectbox(
                "Cut",
                ["Not Specified", "Ideal", "Excellent",
                 "Very Good", "Astor"]
            )

            color = st.selectbox(
                "Color",
                ["D", "E", "F", "G", "H", "Not Specified"]
            )

            clarity = st.selectbox(
                "Clarity",
                ["VS1", "VS2", "VVS2", "VVS1",
                 "IF", "FL", "Not Specified"]
            )

            carat = st.number_input(
                "Carat Weight",
                min_value=0.1,
                value=1.0
            )

            ratio = st.number_input(
                "Length/Width Ratio",
                min_value=0.1,
                value=1.0
            )

            depth = st.number_input(
                "Depth %",
                min_value=0.1,
                value=63.0
            )

            table = st.number_input(
                "Table %",
                min_value=0.1,
                value=61.0
            )

        with col2:

            st.markdown("#### Finish & Measurements")

            polish = st.selectbox(
                "Polish",
                ["Excellent", "Very Good", "Good", "Not Specified"]
            )

            symmetry = st.selectbox(
                "Symmetry",
                ["Excellent", "Very Good", "Good", "Not Specified"]
            )

            girdle = st.selectbox(
                "Girdle",
                [
                    "Medium to Slightly Thick",
                    "Slightly Thick to Thick",
                    "Medium to Thick",
                    "Thick to Very Thick",
                    "Medium",
                    "Not Specified"
                ]
            )

            culet = st.selectbox(
                "Culet",
                ["Not Specified", "Pointed", "Very Small",
                 "Small", "Medium", "Very Large"]
            )

            length = st.number_input(
                "Length",
                min_value=0.1,
                value=6.0
            )

            width = st.number_input(
                "Width",
                min_value=0.1,
                value=6.0
            )

            height = st.number_input(
                "Height",
                min_value=0.1,
                value=3.7
            )

            diamond_type = st.selectbox(
                "Diamond Type",
                ["GIA", "GIA Lab-Grown", "IGI Lab-Grown"]
            )

            fluorescence = st.selectbox(
                "Fluorescence",
                ["Not Specified", "Faint", "Medium", "Strong"]
            )

        submit = st.form_submit_button(
            "💎 Predict Market Price",
            use_container_width=True
        )

    if submit:

        input_data = pd.DataFrame([{
            "Shape": shape,
            "Cut": cut,
            "Color": color,
            "Clarity": clarity,
            "Carat Weight": carat,
            "Length/Width Ratio": ratio,
            "Depth %": depth,
            "Table %": table,
            "Polish": polish,
            "Symmetry": symmetry,
            "Girdle": girdle,
            "Culet": culet,
            "Length": length,
            "Width": width,
            "Height": height,
            "Type": diamond_type,
            "Fluorescence": fluorescence
        }])

        try:
            prediction = model2.predict(input_data)[0]

            show_result(
                "PREDICTED POLISHED MARKET LISTED PRICE",
                prediction
            )

        except Exception as e:
            st.error("Prediction failed.")
            st.exception(e)

# ==========================================
# ABOUT PROJECT
# ==========================================

elif page == "About Project":

    show_header(
        "About Diamond Intelligence",
        "Machine Learning for diamond price estimation"
    )

    st.markdown("### Project Objective")

    st.write(
        "Diamond Intelligence uses machine learning regression "
        "models to estimate listed diamond prices from their "
        "quality, physical characteristics and market category."
    )

    st.markdown("### Technology Stack")

    st.markdown("""
    - Python
    - Pandas and NumPy
    - Scikit-learn
    - XGBoost
    - Random Forest
    - Joblib
    - Streamlit
    """)

    st.markdown("### Prediction Models")

    st.markdown("""
    **Model 1:** Diamond Selling Price Prediction

    **Model 2:** Polished Diamond Market Price Prediction
    """)

    st.warning(
        "These models estimate historical dataset-based listed prices. "
        "They do not guarantee actual negotiated selling prices, "
        "business profit or real-time market valuations."
    )

# ==========================================
# FOOTER
# ==========================================

st.markdown('<div class="gold-line"></div>', unsafe_allow_html=True)

st.markdown(
    """
    <p style="text-align:center;color:#B8C0CC;">
        💎 Diamond Intelligence | Machine Learning Project
        <br>
        Intelligent Insights. Smarter Diamond Pricing.
    </p>
    """,
    unsafe_allow_html=True
)
