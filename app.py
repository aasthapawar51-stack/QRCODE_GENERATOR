import streamlit as st
import qrcode
from io import BytesIO


st.set_page_config(
    page_title="QR Matrix | Galaxy Edition",
    page_icon="🌌",
    layout="wide"
)


st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;500;600;700;800&family=Poppins:wght@300;400;500;600;700&display=swap');

.stApp {
    background:
        radial-gradient(ellipse at 15% 20%, rgba(93, 36, 180, 0.38), transparent 35%),
        radial-gradient(ellipse at 85% 75%, rgba(25, 75, 190, 0.35), transparent 40%),
        radial-gradient(ellipse at 50% 50%, #171044, #070b24 75%);
    color: white;
    font-family: 'Poppins', sans-serif;
}

.stApp::before {
    content: "";
    position: fixed;
    inset: 0;
    pointer-events: none;
    z-index: 0;
    background-image:
        radial-gradient(2px 2px at 20px 30px, white, transparent),
        radial-gradient(2px 2px at 100px 80px, #a78bfa, transparent),
        radial-gradient(1px 1px at 180px 140px, white, transparent),
        radial-gradient(2px 2px at 260px 50px, #60a5fa, transparent);
    background-size: 300px 200px;
    opacity: 0.7;
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
}

h1, h2, h3 {
    font-family: 'Orbitron', sans-serif !important;
}

.hero {
    text-align: center;
    padding: 25px 10px 35px;
}

.hero h1 {
    font-size: clamp(32px, 5vw, 55px);
    background: linear-gradient(90deg, #60a5fa, #c084fc, #f0abfc);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 5px;
}

.hero p {
    color: #c4b5fd;
    letter-spacing: 3px;
}

.glass {
    background: rgba(25, 24, 75, 0.65);
    border: 1px solid rgba(167, 139, 250, 0.55);
    border-radius: 22px;
    padding: 25px;
    box-shadow: 0 0 25px rgba(124, 58, 237, 0.18);
    margin-bottom: 18px;
}

.stTextInput input {
    background: rgba(12, 17, 55, 0.9);
    color: white;
    border: 1px solid #8b5cf6;
    border-radius: 12px;
}

.stButton button {
    width: 100%;
    border: none;
    border-radius: 14px;
    color: white;
    font-weight: 700;
    background: linear-gradient(100deg, #2563eb, #9333ea, #c026d3);
    box-shadow: 0 0 18px rgba(168, 85, 247, 0.5);
    padding: 12px;
    transition: 0.3s;
}

.stButton button:hover {
    transform: translateY(-3px);
    box-shadow: 0 0 28px #a855f7;
    color: white;
}

.feature {
    background: rgba(28, 27, 82, 0.7);
    border: 1px solid rgba(129, 140, 248, 0.4);
    border-radius: 17px;
    text-align: center;
    padding: 20px 10px;
    min-height: 140px;
}

.feature h3 {
    font-size: 17px;
    color: #c4b5fd;
}

.feature p {
    font-size: 13px;
    color: #ddd6fe;
}

.footer {
    text-align: center;
    color: #c4b5fd;
    padding: 35px 5px 10px;
}

label, .stMarkdown, .stCaption {
    color: white;
}

</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------

st.markdown("""
<div class="hero">
    <h1>✦ QR MATRIX ✦</h1>
    <p>SCAN • SHARE • CONNECT</p>
    <p>🌌 Your Ultimate QR Generator 🌌</p>
</div>
""", unsafe_allow_html=True)


left, right = st.columns([1.3, 1], gap="large")

with left:

    st.markdown("""
    <div class="glass">
        <h2>🪐 Enter Your Information</h2>
        <p>Add text, URL or any data to generate your QR code.</p>
    </div>
    """, unsafe_allow_html=True)

    data = st.text_input(
        "Enter information",
        placeholder="https://example.com or any text..."
    )

    st.markdown("### 🎨 Customize Your QR")

    col1, col2 = st.columns(2)

    with col1:
        foreground = st.color_picker(
            "Foreground Color",
            "#000000"
        )

    with col2:
        background = st.color_picker(
            "Background Color",
            "#FFFFFF"
        )

    size = st.selectbox(
        "QR Code Size",
        ["Small", "Medium", "Large"]
    )

    size_values = {
        "Small": 6,
        "Medium": 10,
        "Large": 14
    }

    if st.button("✨ GENERATE QR CODE"):

        if not data.strip():
            st.warning("Please enter some information first!")

        else:
            try:
                qr = qrcode.QRCode(
                    version=None,
                    error_correction=qrcode.constants.ERROR_CORRECT_H,
                    box_size=size_values[size],
                    border=4
                )

                qr.add_data(data.strip())
                qr.make(fit=True)

                img = qr.make_image(
                    fill_color=foreground,
                    back_color=background
                ).convert("RGB")

                buffer = BytesIO()
                img.save(buffer, format="PNG")

                st.session_state["qr_image"] = buffer.getvalue()
                st.session_state["qr_data"] = data.strip()

                st.success("Your QR code is ready!")

            except Exception as e:
                st.error(f"Unable to generate QR code: {e}")


with right:

    st.markdown("""
    <div class="glass">
        <h2>✨ Your QR Code</h2>
        <p>Your generated QR code appears here.</p>
    </div>
    """, unsafe_allow_html=True)

    if "qr_image" in st.session_state:

        st.image(
            st.session_state["qr_image"],
            caption="Scan to explore the magic!",
            width=280
        )

        st.download_button(
            label="⬇ Download QR Code",
            data=st.session_state["qr_image"],
            file_name="QR_Matrix.png",
            mime="image/png"
        )

    else:
        st.info("Your QR code will appear here after generation.")


st.markdown("## ✨ Explore the Features")

c1, c2, c3, c4 = st.columns(4)

features = [
    ("⚡", "Fast & Easy", "Generate QR codes in seconds"),
    ("🎨", "Customizable", "Choose colours and size"),
    ("🛡️", "High Quality", "Clear QR code images"),
    ("⬇️", "Easy Download", "Download as PNG")
]

for col, feature in zip([c1, c2, c3, c4], features):
    with col:
        st.markdown(f"""
        <div class="feature">
            <h2>{feature[0]}</h2>
            <h3>{feature[1]}</h3>
            <p>{feature[2]}</p>
        </div>
        """, unsafe_allow_html=True)


st.markdown("""
<div class="footer">
    ✦ QR MATRIX ✦<br>
    Made with ❤️ for Innovators
</div>
""", unsafe_allow_html=True)

import streamlit as st
import qrcode
from io import BytesIO


st.set_page_config(
    page_title="QR Matrix | Galaxy Edition",
    page_icon="🌌",
    layout="wide"
)


st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;500;600;700;800&family=Poppins:wght@300;400;500;600;700&display=swap');

.stApp {
    background:
        radial-gradient(ellipse at 15% 20%, rgba(93, 36, 180, 0.38), transparent 35%),
        radial-gradient(ellipse at 85% 75%, rgba(25, 75, 190, 0.35), transparent 40%),
        radial-gradient(ellipse at 50% 50%, #171044, #070b24 75%);
    color: white;
    font-family: 'Poppins', sans-serif;
}

.stApp::before {
    content: "";
    position: fixed;
    inset: 0;
    pointer-events: none;
    z-index: 0;
    background-image:
        radial-gradient(2px 2px at 20px 30px, white, transparent),
        radial-gradient(2px 2px at 100px 80px, #a78bfa, transparent),
        radial-gradient(1px 1px at 180px 140px, white, transparent),
        radial-gradient(2px 2px at 260px 50px, #60a5fa, transparent);
    background-size: 300px 200px;
    opacity: 0.7;
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
}

h1, h2, h3 {
    font-family: 'Orbitron', sans-serif !important;
}

.hero {
    text-align: center;
    padding: 25px 10px 35px;
}

.hero h1 {
    font-size: clamp(32px, 5vw, 55px);
    background: linear-gradient(90deg, #60a5fa, #c084fc, #f0abfc);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 5px;
}

.hero p {
    color: #c4b5fd;
    letter-spacing: 3px;
}

.glass {
    background: rgba(25, 24, 75, 0.65);
    border: 1px solid rgba(167, 139, 250, 0.55);
    border-radius: 22px;
    padding: 25px;
    box-shadow: 0 0 25px rgba(124, 58, 237, 0.18);
    margin-bottom: 18px;
}

.stTextInput input {
    background: rgba(12, 17, 55, 0.9);
    color: white;
    border: 1px solid #8b5cf6;
    border-radius: 12px;
}

.stButton button {
    width: 100%;
    border: none;
    border-radius: 14px;
    color: white;
    font-weight: 700;
    background: linear-gradient(100deg, #2563eb, #9333ea, #c026d3);
    box-shadow: 0 0 18px rgba(168, 85, 247, 0.5);
    padding: 12px;
    transition: 0.3s;
}

.stButton button:hover {
    transform: translateY(-3px);
    box-shadow: 0 0 28px #a855f7;
    color: white;
}

.feature {
    background: rgba(28, 27, 82, 0.7);
    border: 1px solid rgba(129, 140, 248, 0.4);
    border-radius: 17px;
    text-align: center;
    padding: 20px 10px;
    min-height: 140px;
}

.feature h3 {
    font-size: 17px;
    color: #c4b5fd;
}

.feature p {
    font-size: 13px;
    color: #ddd6fe;
}

.footer {
    text-align: center;
    color: #c4b5fd;
    padding: 35px 5px 10px;
}

label, .stMarkdown, .stCaption {
    color: white;
}

</style>
""", unsafe_allow_html=True)


st.markdown("""
<div class="hero">
    <h1>✦ QR MATRIX ✦</h1>
    <p>SCAN • SHARE • CONNECT</p>
    <p>🌌 Your Ultimate QR Generator 🌌</p>
</div>
""", unsafe_allow_html=True)


left, right = st.columns([1.3, 1], gap="large")

with left:

    st.markdown("""
    <div class="glass">
        <h2>🪐 Enter Your Information</h2>
        <p>Add text, URL or any data to generate your QR code.</p>
    </div>
    """, unsafe_allow_html=True)

    data = st.text_input(
        "Enter information",
        placeholder="https://example.com or any text..."
    )

    st.markdown("### 🎨 Customize Your QR")

    col1, col2 = st.columns(2)

    with col1:
        foreground = st.color_picker(
            "Foreground Color",
            "#000000"
        )

    with col2:
        background = st.color_picker(
            "Background Color",
            "#FFFFFF"
        )

    size = st.selectbox(
        "QR Code Size",
        ["Small", "Medium", "Large"]
    )

    size_values = {
        "Small": 6,
        "Medium": 10,
        "Large": 14
    }

    if st.button("✨ GENERATE QR CODE"):

        if not data.strip():
            st.warning("Please enter some information first!")

        else:
            try:
                qr = qrcode.QRCode(
                    version=None,
                    error_correction=qrcode.constants.ERROR_CORRECT_H,
                    box_size=size_values[size],
                    border=4
                )

                qr.add_data(data.strip())
                qr.make(fit=True)

                img = qr.make_image(
                    fill_color=foreground,
                    back_color=background
                ).convert("RGB")

                buffer = BytesIO()
                img.save(buffer, format="PNG")

                st.session_state["qr_image"] = buffer.getvalue()
                st.session_state["qr_data"] = data.strip()

                st.success("Your QR code is ready!")

            except Exception as e:
                st.error(f"Unable to generate QR code: {e}")


with right:

    st.markdown("""
    <div class="glass">
        <h2>✨ Your QR Code</h2>
        <p>Your generated QR code appears here.</p>
    </div>
    """, unsafe_allow_html=True)

    if "qr_image" in st.session_state:

        st.image(
            st.session_state["qr_image"],
            caption="Scan to explore the magic!",
            width=280
        )

        st.download_button(
            label="⬇ Download QR Code",
            data=st.session_state["qr_image"],
            file_name="QR_Matrix.png",
            mime="image/png"
        )

    else:
        st.info("Your QR code will appear here after generation.")


st.markdown("## ✨ Explore the Features")

c1, c2, c3, c4 = st.columns(4)

features = [
    ("⚡", "Fast & Easy", "Generate QR codes in seconds"),
    ("🎨", "Customizable", "Choose colours and size"),
    ("🛡️", "High Quality", "Clear QR code images"),
    ("⬇️", "Easy Download", "Download as PNG")
]

for col, feature in zip([c1, c2, c3, c4], features):
    with col:
        st.markdown(f"""
        <div class="feature">
            <h2>{feature[0]}</h2>
            <h3>{feature[1]}</h3>
            <p>{feature[2]}</p>
        </div>
        """, unsafe_allow_html=True)


st.markdown("""
<div class="footer">
    ✦ QR MATRIX ✦<br>
    Made with ❤️ for Innovators
</div>
""", unsafe_allow_html=True)

