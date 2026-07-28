import streamlit as st
import pandas as pd
import pickle
import joblib # Import joblib

# --- Custom CSS for Glass Morphism Theme with Background Image and subtle animation ---
st.markdown(
    """
    <style>
    /* !!! MAXIMALLY AGGRESSIVE CSS OVERRIDE !!! */

    /* Ensure body itself is transparent */
    body {
        background-color: transparent !important;
    }

    /* Set full page background on html - VERY DISTINCT FOR TESTING */
    html {
        height: 100%;
        margin: 0;
        padding: 0;
        overflow-x: hidden; /* Prevent horizontal scrollbar */
        /* New abstract insurance-themed background */
        background: linear-gradient(135deg, rgba(161, 196, 253, 0.95), rgba(194, 233, 251, 0.95)), 
                    url('https://images.unsplash.com/photo-1549032333-e83693ac7694?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=MnwzNTkyOXwwfDF8cGFnZWR8fHxlbnwwfHx8fA&ixlib=rb-1.2.1&q=80&w=1920') center center / cover no-repeat fixed;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        color: white !important; /* Global default text color */
    }

    /* Aggressively force transparency on ALL known Streamlit containers and their common children */
    [data-testid^="st"]:not([data-testid^="stVerticalBlock"]):not([data-testid^="stHorizontalBlock"]),
    [data-testid^="st"] > div:not([data-testid^="stVerticalBlock"]):not([data-testid^="stHorizontalBlock"]),
    .main,
    .main > div,
    .main .block-container,
    .st-emotion-cache-z5fcl4, /* Common div for widgets */
    .st-emotion-cache-1r1d48x, /* Another common div for widgets */
    .st-emotion-cache-1ja0y4c, /* Generic container */
    .st-emotion-cache-1cpxcw8, /* Often a light grey background */
    .st-emotion-cache-q8spsw, /* Another common background-like element */
    .st-emotion-cache-1v0x1z, /* Generic widget container */
    .st-emotion-cache-1wb0f7q, /* Some other common input containers */
    .st-emotion-cache-1y4qm01, /* Generic input-like wrapper */
    header, nav { /* Generic header/nav elements if they appear */
        background-color: transparent !important;
        border: none !important;
        box-shadow: none !important;
        color: inherit !important; /* Inherit text color from HTML/body */
    }

    /* Specific adjustments for block container layout */
    .main .block-container {
        max-width: 800px; /* Constrain width for better appearance */
        padding-top: 30px !important; /* Add some top padding */
        padding-bottom: 30px !important; /* Add some bottom padding */
        padding-left: 20px !important; /* Add some left padding */
        padding-right: 20px !important; /* Add some right padding */
    }

    /* Glass morphism effect for the actual content block - NOW DARKER */
    /* Applying to Streamlit vertical and horizontal blocks that hold content */
    [data-testid="stVerticalBlock"],
    [data-testid="stHorizontalBlock"] {
        background: rgba(0, 0, 0, 0.4) !important; /* Darker glass effect on this layer */
        backdrop-filter: blur(10px) !important;
        -webkit-backdrop-filter: blur(10px) !important;
        border: 1px solid rgba(255, 255, 255, 0.3) !important; /* Lighter border for contrast */
        border-radius: 15px !important;
        box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.37) !important;
        padding: 30px !important;
        margin-top: 20px !important;
        margin-bottom: 20px !important;
        overflow: hidden;
        position: relative;
        z-index: 2; /* Ensure it's above the background */
    }

    /* Subtle shimmer/light leak effect on the glass-morphism elements */
    @keyframes shimmer {
        0% { background-position: -200% 0; }
        100% { background-position: 200% 0; }
    }

    /* Apply shimmer to glass-morphism elements */
    [data-testid="stVerticalBlock"]::before,
    [data-testid="stHorizontalBlock"]::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, rgba(255,255,255,0) 0%, rgba(255,255,255,0.4) 50%, rgba(255,255,255,0) 100%); /* Stronger shimmer */
        background-size: 200% 100%;
        animation: shimmer 5s infinite linear; /* Faster animation */
        pointer-events: none;
        z-index: 1;
        border-radius: 15px;
    }

    /* Adjust Streamlit elements for better contrast on background */
    h1, h2, h3, h4, h5, h6 {
        color: white !important; /* Headings white for dark background */
        text-shadow: 0 2px 4px rgba(0,0,0,0.2);
    }
    /* Generic text elements - force white for contrast */
    .st-emotion-cache-eczf16, /* Streamlit text */
    .st-emotion-cache-10q0tfq, /* Another common text class */
    .st-emotion-cache-ue6h4q, /* Yet another text class */
    div[data-testid^="stMarkdownContainer"],
    label, span, p { /* Broad selection for text */
        color: white !important; /* Force white text for visibility */
    }

    /* Style for input fields */
    .st-emotion-cache-1g0qf8t, /* Text input container */
    .st-emotion-cache-13m9yqg, /* Number input container */
    .st-emotion-cache-1av2d1h, /* Selectbox container */
    div[data-testid^="stTextInput"],
    div[data-testid^="stNumberInput"],
    div[data-testid^="stSelectbox"] {
        background: rgba(255, 255, 255, 0.1) !important; /* Lighter transparent input background */
        border: 1px solid rgba(255, 255, 255, 0.2) !important; /* Lighter border */
        border-radius: 8px !important;
        color: white !important; /* Input text white */
    }
    /* Input text color */
    .st-emotion-cache-1g0qf8t input,
    .st-emotion-cache-13m9yqg input,
    .st-emotion-cache-1v0x1z div[role="listbox"] {
        color: white !important;
    }
    /* Selectbox dropdown arrow */
    .st-emotion-cache-1v0x1z .st-emotion-cache-c3w03w {
         color: white !important;
    }

    /* Style for buttons */
    .st-emotion-cache-1oe5f06, /* Common button class */
    .st-emotion-cache-czk3ad, /* Another button class */
    div[data-testid^="stButton"] button {
        background: linear-gradient(135deg, #1f3887, #4a6fa3) !important; /* Darker blue gradient */
        color: white !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 10px 20px !important;
        font-size: 16px !important;
        cursor: pointer !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 15px 0 rgba(0, 0, 0, 0.2) !important;
    }

    .st-emotion-cache-1oe5f06:hover,
    .st-emotion-cache-czk3ad:hover,
    div[data-testid^="stButton"] button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 20px 0 rgba(0, 0, 0, 0.3) !important;
    }

    /* Style for success/error messages */
    .st-emotion-cache-v0659z, /* Success message */
    .st-emotion-cache-1g83ad7, /* Error message */
    .st-emotion-cache-e3g6d0, /* Info message */
    div[data-testid^="stAlert"] {
        background: rgba(0, 0, 0, 0.4) !important;
        border-left: 5px solid #6a82fb !important; /* Blue border */
        border-radius: 5px !important;
        padding: 10px !important;
        margin-top: 15px !important;
        color: white !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# --- Load your trained model ---
# IMPORTANT: Replace 'your_model.pkl' with the actual path to your trained model file.
# The model should be compatible with the input features created below.
try:
    # Changed from pickle.load to joblib.load
    model = joblib.load('lr_model.joblib')
    st.success("Model loaded successfully!")
except FileNotFoundError:
    st.error("Model file 'lr_model.joblib' not found. Please upload your model and update the path.")
    model = None # Set model to None if loading fails
except Exception as e:
    st.error(f"Error loading model: {e}")
    model = None

# --- Streamlit UI ---
st.title("Insurance Charges Prediction App")
st.write("Enter the details below to predict insurance charges.")

# Input fields
claim_amount = st.number_input("Claim Amount", min_value=0.0, format="%.2f")
past_consultations = st.number_input("Number of Past Consultations", min_value=0, step=1)
hospital_expenditure = st.number_input("Hospital Expenditure", min_value=0.0, format="%.2f")
annual_salary = st.number_input("Annual Salary", min_value=0.0, format="%.2f")
children = st.number_input("Number of Children", min_value=0, max_value=5, step=1)
smoker_option = st.selectbox("Is the person a smoker?", ["No", "Yes"])

# Convert smoker option to numerical (0 for No, 1 for Yes)
smoker = 1 if smoker_option == "Yes" else 0

# Prediction button
if st.button("Predict Charges"):
    if model is not None:
        # Create a DataFrame for prediction
        input_data = pd.DataFrame({
            'claim_amount': [claim_amount],
            'past_consultations': [past_consultations],
            'hospital_expenditure': [hospital_expenditure],
            'annual_salary': [annual_salary],
            'children': [children],
            'smoker': [smoker]
            # Add any other features your model expects, ensuring their order and names match training data
        })

        try:
            prediction = model.predict(input_data)[0]
            st.success(f"Predicted Insurance Charges: ${prediction:,.2f}")
        except Exception as e:
            st.error(f"Error during prediction: {e}. Please ensure your model expects the provided input format.")
    else:
        st.warning("Model not loaded. Please ensure the model file is correctly specified and accessible.")
