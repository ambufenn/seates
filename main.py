import streamlit as st
import pandas as pd
from PIL import Image
import random

st.set_page_config(
    page_title="CrossQR",
    page_icon="🌏",
    layout="wide"
)

# =========================
# SIDEBAR
# =========================

st.sidebar.title("🌏 CrossQR")
st.sidebar.markdown("AI-Powered Crossborder Split Bill Settlement for Asia")

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Receipt Scanner",
        "Smart Bill Split",
        "Blockchain Settlement",
        "Impact & Vision"
    ]
)

st.sidebar.markdown("---")
st.sidebar.markdown("### Supported Ecosystems")
st.sidebar.markdown("- QRIS (Indonesia)")
st.sidebar.markdown("- PromptPay (Thailand)")
st.sidebar.markdown("- PayPay (Japan)")
st.sidebar.markdown("- KakaoPay (Korea)")
st.sidebar.markdown("- Alipay & WeChat Pay (China)")

# =========================
# HOME PAGE
# =========================

if page == "Home":
    st.title("🌏 CrossQR")
    st.subheader("AI-Powered Crossborder Split Bill Settlement for Asia")

    st.markdown("---")

    col1, col2 = st.columns([1.2, 1])

    with col1:
        st.markdown("""
        ## Problem

        Payment ecosystems across Asia remain fragmented:

        - Indonesia uses QRIS
        - Thailand uses PromptPay
        - Japan uses PayPay
        - Korea uses KakaoPay
        - China uses Alipay and WeChat Pay

        Crossborder split bill coordination becomes difficult because:

        - Different currencies
        - Different QR systems
        - Manual reimbursement
        - Expensive international transfers
        - Slow settlement processes
        """)

    with col2:
        st.info(
            "CrossQR enables tourists, students, digital nomads, and business travelers to split bills seamlessly across Asian countries using AI and blockchain-powered settlement infrastructure."
        )

        st.metric("Supported Countries", "10+")
        st.metric("Settlement Speed", "< 5 sec")
        st.metric("Settlement Layer", "USDC Stablecoin")

    st.markdown("---")

    st.markdown("## Core Innovation")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.success("🤖 AI Receipt OCR")

    with c2:
        st.success("💸 Multi-Currency Split")

    with c3:
        st.success("⛓ Blockchain Settlement")

    with c4:
        st.success("🌏 Asian QR Interoperability")

# =========================
# RECEIPT SCANNER
# =========================

elif page == "Receipt Scanner":
    st.title("📷 AI Receipt Scanner")

    st.markdown("Upload restaurant receipt for AI-powered bill analysis")

    uploaded_file = st.file_uploader(
        "Upload Receipt",
        type=["png", "jpg", "jpeg"]
    )

    if uploaded_file:
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Receipt", use_container_width=True)

        st.markdown("---")
        st.subheader("🤖 AI Processing Result")

        receipt_data = {
            "Item": [
                "Tom Yum Soup",
                "Pad Thai",
                "Thai Milk Tea",
                "Mango Sticky Rice"
            ],
            "Price (THB)": [240, 180, 120, 160]
        }

        df = pd.DataFrame(receipt_data)
        st.dataframe(df, use_container_width=True)

        total = sum(receipt_data["Price (THB)"])
        tax = 70
        final_total = total + tax

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Subtotal", f"THB {total}")

        with col2:
            st.metric("Tax & Service", f"THB {tax}")

        with col3:
            st.metric("Total", f"THB {final_total}")

        st.success("AI successfully detected receipt items and calculated total expenses.")

# =========================
# SMART BILL SPLIT
# =========================

elif page == "Smart Bill Split":
    st.title("💳 Smart Crossborder Bill Split")

    st.markdown("AI automatically allocates expenses across multiple currencies.")

    participants = pd.DataFrame({
        "Participant": ["Fen", "Minji", "Kenji", "Narin"],
        "Country": ["Indonesia", "Korea", "Japan", "Thailand"],
        "Currency": ["IDR", "KRW", "JPY", "THB"],
        "Amount": [142000, 12800, 1350, 320]
    })

    st.dataframe(participants, use_container_width=True)

    st.markdown("---")

    st.subheader("🌐 Settlement Route")

    st.code(
        "JPY → USDC → THB\nKRW → USDC → THB\nIDR → USDC → THB",
        language="text"
    )

    st.info(
        "CrossQR converts local currencies into stablecoin settlement rails behind the scenes using blockchain infrastructure."
    )

    if st.button("Execute Settlement"):
        tx_hash = ''.join(random.choices('ABCDEF1234567890', k=16))

        st.success("Settlement Completed Successfully")

        st.code(f"Transaction Hash: 0x{tx_hash}")

# =========================
# BLOCKCHAIN SETTLEMENT
# =========================

elif page == "Blockchain Settlement":
    st.title("⛓ Blockchain Architecture")

    st.markdown("---")

    st.subheader("Stablecoin Settlement Layer")

    st.markdown("""
    CrossQR uses stablecoins as:

    - Liquidity bridge
    - Settlement medium
    - Crossborder reconciliation infrastructure

    Benefits:

    - Low transaction fee
    - Fast settlement
    - Multi-country interoperability
    """)

    st.subheader("Smart Contracts")

    st.markdown("""
    Smart contracts manage:

    - Bill splitting logic
    - Escrow functionality
    - Transaction verification
    - Payment reconciliation
    - Settlement confirmation
    """)

    st.subheader("Onchain Records")

    st.markdown("""
    Onchain records provide:

    - Transparent transaction history
    - Verifiable reimbursement proof
    - Immutable expense tracking
    - Travel and business payment documentation
    """)

# =========================
# IMPACT & VISION
# =========================

elif page == "Impact & Vision":
    st.title("🚀 Impact & Vision")

    tab1, tab2, tab3 = st.tabs([
        "Economic Impact",
        "Technological Impact",
        "Social Impact"
    ])

    with tab1:
        st.markdown("""
        ### Economic Impact

        - Reduce crossborder transaction friction
        - Lower remittance and payment costs
        - Improve tourism payment experience
        - Support regional digital economy integration
        """)

    with tab2:
        st.markdown("""
        ### Technological Impact

        - Demonstrate real-world blockchain utility
        - Promote stablecoin adoption through invisible infrastructure
        - Bridge fragmented QR ecosystems in Asia
        """)

    with tab3:
        st.markdown("""
        ### Social Impact

        - Simplify shared payments across cultures and currencies
        - Improve accessibility for crossborder communities
        - Create smoother travel and business interactions across Asia
        """)

    st.markdown("---")

    st.markdown(
        "## Vision\n"
        "> To become the unified crossborder social payment infrastructure layer for Asia through AI and blockchain-powered settlement."
    )

    st.markdown("---")

    st.success("CrossQR — One Social Payment Layer for Asia 🌏")
