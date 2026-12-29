"""Interactive Streamlit application for the laptop price predictor."""
import streamlit as st

from prediction import LaptopSpec, load_artifacts, predict_price_usd


st.set_page_config(page_title="Laptop Price Predictor", page_icon="💻", layout="wide")
st.title("Laptop Price Predictor 💻")
st.caption("Estimate a laptop price from its hardware specifications. Educational model, not a current retail quote.")

@st.cache_resource
def get_artifacts():
    return load_artifacts()


try:
    pipeline, df = get_artifacts()
except (OSError, ValueError, ImportError) as error:
    st.error(f"Unable to load the bundled model: {error}")
    st.stop()

left, right = st.columns(2)
with left:
    company = st.selectbox("Brand", df["Company"].unique())
    touchscreen = st.selectbox("Touchscreen", ["No", "Yes"])
    weight = st.number_input("Weight of laptop in kg", min_value=0.1, value=1.5, step=0.1)
    screen_inches = st.number_input("Screen Size (in Inches)", min_value=0.1, value=15.6, step=0.1)
    hdd = st.selectbox("HDD (GB)", [0, 128, 256, 512, 1024, 2048])
    resolution = st.selectbox("Screen Resolution", [
        "1920x1080", "1366x768", "1600x900", "3840x2160", "3200x1800",
        "2880x1800", "2560x1600", "2560x1440", "2304x1440",
    ])
    os_type = st.selectbox("OS Type", df["os"].unique())
with right:
    laptop_type = st.selectbox("Type", df["TypeName"].unique())
    ram = st.selectbox("RAM (GB)", df["Ram"].unique())
    ips = st.selectbox("IPS Display", ["No", "Yes"])
    cpu = st.selectbox("CPU Brand", df["Cpu brand"].unique())
    ssd = st.selectbox("SSD (GB)", [0, 8, 128, 256, 512, 1024])
    gpu = st.selectbox("GPU Brand", df["Gpu brand"].unique())

if st.button("Predict Price", type="primary"):
    spec = LaptopSpec(
        company=company, laptop_type=laptop_type, ram_gb=int(ram), weight_kg=weight,
        touchscreen=touchscreen == "Yes", ips=ips == "Yes", screen_inches=screen_inches,
        resolution=resolution, cpu=cpu, hdd_gb=hdd, ssd_gb=ssd, gpu=gpu, os=os_type,
    )
    try:
        price = predict_price_usd(pipeline, spec)
    except (ValueError, TypeError) as error:
        st.error(f"Could not calculate an estimate: {error}")
    else:
        st.metric("Estimated laptop price", f"$ {price:,.2f}")
        st.caption("Illustrative USD estimate using the original project's fixed conversion factor (0.014), not a live exchange rate.")
