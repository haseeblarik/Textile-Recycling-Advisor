import streamlit as st

# Page ki setting
st.set_page_config(page_title="Textile Recycling & Upcycling Advisor", page_icon="♻️")

# App ka Title aur Description
st.title("♻️ Clothes Recycling & Upcycling Advisor")
st.write("Apne purane kapron ki details select karein aur janein ke unhein eco-friendly tareeqe se kaise reuse, donate, ya recycle kiya ja sakta hai.")

st.divider()

# User Inputs (Dropdown menus)
col1, col2, col3 = st.columns(3)

with col1:
    garment_type = st.selectbox(
        "1. Garment Type (Kapre ki qisam):",
        ["T-Shirt / Top", "Jeans / Denim", "Sweater / Jacket", "Dress / Kurta", "Bed Sheet / Towel"]
    )

with col2:
    fiber_type = st.selectbox(
        "2. Fiber Material (Kapre ka dhaga):",
        ["Cotton (Sooti)", "Polyester / Synthetic", "Wool (Ooni)", "Denim", "Blended (Mix)"]
    )

with col3:
    condition = st.selectbox(
        "3. Condition (Kapre ki halat):",
        ["Good (Achi halat - pehnne layak)", "Slightly Worn (Thora purana / halka phata)", "Damaged / Stained (Zyada phata ya daagh wala)"]
    )

st.write("")  # Thori khali jagah ke liye

# Button aur Logic
if st.button("Get Eco-Friendly Advice 🌱", type="primary"):
    st.subheader("💡 Aapke Liye Mashwara:")

    # Condition 1: Agar kapra achi halat mein hai
    if condition == "Good (Achi halat - pehnne layak)":
        st.success("**Best Option: Donate ya Swap Karein!**")
        st.write(f"Kyunke aapki **{garment_type}** achi halat mein hai, isay phenkne ya kaatne ki zaroorat nahi:")
        st.markdown("""
        * **Donation:** Kisi zarooratmand ko dein ya local charity box mein dalein.
        * **Clothing Swap:** Apne doston ya family ke sath kapre exchange karein.
        * **Resell:** Online thrift stores par bech kar naye kapron ke paise jama karein.
        """)

    # Condition 2: Agar kapra thora purana hai
    elif condition == "Slightly Worn (Thora purana / halka phata)":
        st.info("**Best Option: Upcycling (Nayi cheez banayein)!**")
        st.write(f"Thori si mehnat se aap apni purani **{garment_type}** ko ek naya look de sakte hain:")

        if garment_type == "Jeans / Denim" or fiber_type == "Denim":
            st.markdown("""
            * **Denim Bag:** Purani jeans ko kaat kar mazboot tote bag ya pouch banayein.
            * **Shorts / Skirt:** Agar neeche se kharab hai to kaat kar shorts bana lein.
            * **Patches:** Iske kapre ko doosre kapron par design (patchwork) ke liye istemal karein.
            """)
        elif garment_type == "T-Shirt / Top":
            st.markdown("""
            * **Tote Bag:** Bina silai kiye T-shirt ko kaat kar grocery bag banayein.
            * **Crop Top / Tie-Dye:** Purane rang ko chupane ke liye tie-dye karein ya style badal lein.
            * **Cushion Cover:** T-shirt ke kapre se takiye ka ghilaf banayein.
            """)
        else:
            st.markdown("""
            * **Alteration:** Tailor se thori fitting ya design change karwa kar naya style banayein.
            * **Home Decor:** Chote cushions, table mats, ya plant pot covers banayein.
            """)

    # Condition 3: Agar kapra bilkul kharab ya daagh wala hai
    else:
        st.warning("**Best Option: Recycling ya Cleaning Rags!**")
        st.write(f"Ye **{garment_type}** pehnne layak nahi rahi, lekin kachre mein phenkne ke bajaye ye karein:")

        if fiber_type in ["Cotton (Sooti)", "Wool (Ooni)", "Denim"]:
            st.markdown(f"""
            * **Cleaning Cloths:** **{fiber_type}** pani acha jazb karta hai, isay kaat kar ghar ki safai (dusting) ke kapre banayein.
            * **Composting (Khad):** Agar ye 100% pure {fiber_type} hai (bina plastic buttons/zip ke), to chote tukre kar ke mitti mein dabaya ja sakta hai, ye khud gal kar khad ban jayega.
            * **Stuffing:** Chote tukre kaat kar pet beds ya cushions bharne ke liye istemal karein.
            """)
        else:
            st.markdown(f"""
            * **Textile Recycling Bin:** **{fiber_type}** mitti mein nahi galta, isliye isay kisi textile recycling drop-off bin mein dalein jahan isay industrial insulation ya carpet padding banaya jata hai.
            * **Stuffing Material:** Purane takiyon ya soft toys ki bharai ke liye kaat kar istemal karein.
            """)

st.divider()
st.caption("Developed for Sustainable Fashion & Textile Waste Reduction 🌍")
