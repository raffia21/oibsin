import streamlit as st
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="AI-Based Waste Classification",
    page_icon="♻️",
    layout="centered"
)

# Title
st.title("♻️ AI-Based Waste Classification for Sustainability")

st.write(
    "This application classifies waste and suggests sustainable disposal methods "
    "to promote environmental sustainability."
)

# Waste selection
st.subheader("🔍 Select the Type of Waste")

waste_type = st.selectbox(
    "Choose waste category:",
    ["Organic", "Plastic", "Paper", "Metal", "Glass", "E-Waste"]
)

# Classification logic
if st.button("Classify Waste"):
    if waste_type == "Organic":
        st.success("🌱 Organic Waste")
        st.write("✅ Disposal Method: Composting or biogas generation")
    elif waste_type == "Plastic":
        st.success("🧴 Plastic Waste")
        st.write("✅ Disposal Method: Recycling or reuse to reduce pollution")
    elif waste_type == "Paper":
        st.success("📄 Paper Waste")
        st.write("✅ Disposal Method: Recycling to save trees")
    elif waste_type == "Metal":
        st.success("🔩 Metal Waste")
        st.write("✅ Disposal Method: Scrap recycling and reuse")
    elif waste_type == "Glass":
        st.success("🍾 Glass Waste")
        st.write("✅ Disposal Method: Glass recycling or reuse")
    elif waste_type == "E-Waste":
        st.success("💻 Electronic Waste")
        st.write("✅ Disposal Method: Authorized e-waste recycling centers")

# Divider
st.divider()

# Graph Section
st.subheader("📊 Waste Distribution Statistics")

data = {
    "Waste Type": ["Organic", "Plastic", "Paper", "Metal", "Glass", "E-Waste"],
    "Percentage (%)": [40, 25, 15, 8, 7, 5]
}

df = pd.DataFrame(data)
st.bar_chart(df.set_index("Waste Type"))

# Divider
st.divider()

# Image Section
st.subheader("♻️ Waste Classification Examples")

st.image(
    "https://static.vecteezy.com/system/resources/previews/022/506/525/large_2x/green-energy-sustainable-industry-environmental-social-and-corporate-governance-concept-free-photo.jpg",
    caption="Different Categories of Waste",
    use_column_width=True
)

# Divider
st.divider()

# Future Scope
st.subheader("🚀 Future Scope")

st.markdown("""
- Image-based waste classification using **Deep Learning (CNN)**.
- Integration with **IoT Smart Bins** for automatic waste segregation.
- Cloud deployment for **real-time public usage**.
- Mobile application support.
- Advanced analytics for sustainable waste management.
""")

# Footer
st.caption("💚 AI for Sustainable Waste Management")