
import os
import sys
import pandas as pd
import streamlit as st
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# Project directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_DIR = os.path.join(BASE_DIR, "data", "processed")
OUTPUT_DIR = os.path.join(BASE_DIR, "outputs", "charts")

# Page configuration
st.set_page_config(
    page_title="Stock Market Data Analyzer",
    page_icon="📈",
    layout="wide"
)

# Custom styling
st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}
.metric-card {
    background-color: white;
    padding: 18px;
    border-radius: 12px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.08);
}
</style>
""", unsafe_allow_html=True)


@st.cache_data
def load_stock_data(filename):
    path = os.path.join(DATA_DIR, filename)

    if os.path.exists(path):
        df = pd.read_csv(path)
        df["Date"] = pd.to_datetime(df["Date"])
        return df

    return None


# Sidebar
st.sidebar.title("📊 Stock Analyzer")

available_stocks = {
    "TCS": "TCS_NS_analysis.csv"
}

selected_stock = st.sidebar.selectbox(
    "Select Stock",
    list(available_stocks.keys())
)

st.sidebar.markdown("---")
st.sidebar.info(
    "Educational stock market analysis project. "
    "Not financial advice."
)

# Load selected stock
df = load_stock_data(available_stocks[selected_stock])

# Main heading
st.title("📈 Stock Market Data Analyzer")
st.write(
    "Analyze historical stock prices, technical indicators "
    "and investment performance."
)

if df is None or df.empty:

    st.error("Stock data not found. Run the data processing modules first.")

else:

    df = df.sort_values("Date")

    # Latest values
    latest_price = df["Close"].iloc[-1]
    first_price = df["Close"].iloc[0]

    total_return = (
        (latest_price / first_price) - 1
    ) * 100 if first_price else 0

    average_price = df["Close"].mean()

    daily_volatility = (
        df["Daily_Return"].std() * (252 ** 0.5) * 100
        if "Daily_Return" in df.columns else 0
    )

    # Metric cards
    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Latest Closing Price",
        f"₹{latest_price:,.2f}"
    )

    col2.metric(
        "Total Price Change",
        f"{total_return:.2f}%"
    )

    col3.metric(
        "Average Closing Price",
        f"₹{average_price:,.2f}"
    )

    col4.metric(
        "Annualized Volatility",
        f"{daily_volatility:.2f}%"
    )

    st.markdown("---")

    # Tabs
    tab1, tab2, tab3, tab4 = st.tabs([
        "Price Analysis",
        "Technical Indicators",
        "Performance",
        "Data Table"
    ])

    # TAB 1: Price Analysis
    with tab1:

        st.subheader("Historical Stock Price")

        fig = go.Figure()

        fig.add_trace(go.Scatter(
            x=df["Date"],
            y=df["Close"],
            name="Closing Price",
            line=dict(width=2)
        ))

        fig.update_layout(
            title=f"{selected_stock} Historical Closing Price",
            xaxis_title="Date",
            yaxis_title="Price (₹)",
            template="plotly_white",
            height=500
        )

        st.plotly_chart(fig, use_container_width=True)

        # Moving averages
        st.subheader("Moving Average Analysis")

        ma_fig = go.Figure()

        ma_fig.add_trace(go.Scatter(
            x=df["Date"],
            y=df["Close"],
            name="Close"
        ))

        for column in ["SMA_20", "SMA_50", "EMA_20", "EMA_50"]:
            if column in df.columns:
                ma_fig.add_trace(go.Scatter(
                    x=df["Date"],
                    y=df[column],
                    name=column
                ))

        ma_fig.update_layout(
            template="plotly_white",
            height=450
        )

        st.plotly_chart(ma_fig, use_container_width=True)

    # TAB 2: Technical Indicators
    with tab2:

        st.subheader("RSI Analysis")

        if "RSI" in df.columns:

            rsi_fig = go.Figure()

            rsi_fig.add_trace(go.Scatter(
                x=df["Date"],
                y=df["RSI"],
                name="RSI"
            ))

            rsi_fig.add_hline(
                y=70,
                line_dash="dash",
                annotation_text="Overbought"
            )

            rsi_fig.add_hline(
                y=30,
                line_dash="dash",
                annotation_text="Oversold"
            )

            rsi_fig.update_layout(
                template="plotly_white",
                height=400,
                yaxis_range=[0, 100]
            )

            st.plotly_chart(rsi_fig, use_container_width=True)

        st.subheader("MACD Analysis")

        if "MACD" in df.columns:

            macd_fig = go.Figure()

            macd_fig.add_trace(go.Scatter(
                x=df["Date"],
                y=df["MACD"],
                name="MACD"
            ))

            if "MACD_Signal" in df.columns:
                macd_fig.add_trace(go.Scatter(
                    x=df["Date"],
                    y=df["MACD_Signal"],
                    name="Signal"
                ))

            macd_fig.update_layout(
                template="plotly_white",
                height=400
            )

            st.plotly_chart(macd_fig, use_container_width=True)

        st.subheader("Bollinger Bands")

        if "BB_Upper" in df.columns and "BB_Lower" in df.columns:

            bb_fig = go.Figure()

            bb_fig.add_trace(go.Scatter(
                x=df["Date"],
                y=df["Close"],
                name="Close"
            ))

            bb_fig.add_trace(go.Scatter(
                x=df["Date"],
                y=df["BB_Upper"],
                name="Upper Band"
            ))

            bb_fig.add_trace(go.Scatter(
                x=df["Date"],
                y=df["BB_Lower"],
                name="Lower Band"
            ))

            bb_fig.update_layout(
                template="plotly_white",
                height=400
            )

            st.plotly_chart(bb_fig, use_container_width=True)

    # TAB 3: Performance
    with tab3:

        st.subheader("Stock Performance Summary")

        if "Daily_Return" in df.columns:

            avg_return = df["Daily_Return"].mean() * 100
            max_return = df["Daily_Return"].max() * 100
            min_return = df["Daily_Return"].min() * 100

            c1, c2, c3 = st.columns(3)

            c1.metric("Average Daily Return", f"{avg_return:.3f}%")
            c2.metric("Best Daily Return", f"{max_return:.3f}%")
            c3.metric("Worst Daily Return", f"{min_return:.3f}%")

            returns_fig = go.Figure()

            returns_fig.add_trace(go.Scatter(
                x=df["Date"],
                y=df["Daily_Return"] * 100,
                name="Daily Return"
            ))

            returns_fig.update_layout(
                title="Daily Returns",
                xaxis_title="Date",
                yaxis_title="Return (%)",
                template="plotly_white",
                height=400
            )

            st.plotly_chart(returns_fig, use_container_width=True)

        if "Drawdown" in df.columns:

            st.subheader("Maximum Drawdown")

            st.metric(
                "Maximum Drawdown",
                f"{df['Drawdown'].min() * 100:.2f}%"
            )

    # TAB 4: Data Table
    with tab4:

        st.subheader("Historical Stock Data")

        st.dataframe(
            df.sort_values("Date", ascending=False),
            use_container_width=True
        )

        csv = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="Download Stock Data CSV",
            data=csv,
            file_name=f"{selected_stock}_analysis.csv",
            mime="text/csv"
        )

st.markdown("---")

st.caption(
    "Stock Market Data Analyzer | Educational research project | "
    "Not financial advice"
)
