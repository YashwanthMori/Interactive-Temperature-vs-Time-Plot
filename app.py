import pandas as pd
import plotly.graph_objects as go
import streamlit as st
from datetime import datetime

st.title("Temperature vs Time Analysis")

uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    df["Time"] = pd.to_datetime(df["Time"], format="%I:%M:%S %p")

    start_time = datetime.strptime("2:33:02 PM", "%I:%M:%S %p")
    df["elapsed_sec"] = (df["Time"] - start_time).dt.total_seconds()
    df["elapsed_min"] = df["elapsed_sec"] / 60

    temperature = df["Temperature"]
    time_min = df["elapsed_min"]

    events = {
        "40V 3.55A": 2,
        "Air flow 1 slpm": 34,
        "Ethylene 0.3 slpm": 51,
        "Ethylene 0.1 slpm": 69,
        "Ethylene 0.2 slpm": 78,
        "Ethylene 0.3 slpm (2)": 88,
        "Ethylene 0.4 slpm": 98,
        "Ethylene 0.3 slpm (3)": 104,
        "Ethylene 0.2 slpm (2)": 111,
        "Ethylene 0.1 slpm (2)": 123
    }

    pmt_events = {
        "421°C": 50,
        "474°C": 67,
        "453°C": 77,
        "465°C": 87,
        "480°C": 97,
        "480.5°C": 103,
        "482°C": 110,
        "464°C": 122,
        "447°C": 126
    }

    def get_temp(minute):
        idx = (df["elapsed_min"] - minute).abs().idxmin()
        return df.loc[idx, "Temperature"]

    event_x = list(events.values())
    event_y = [get_temp(x) for x in event_x]

    pmt_x = list(pmt_events.values())
    pmt_y = [get_temp(x) for x in pmt_x]

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=time_min,
        y=temperature,
        mode='lines',
        name="Temperature",
        line=dict(width=1.5)
    ))

    fig.add_trace(go.Scatter(
        x=event_x,
        y=event_y,
        mode='markers',
        marker=dict(size=12, color="red", symbol="circle-open", line=dict(width=2)),
        name="Events",
        text=list(events.keys())
    ))

    fig.add_trace(go.Scatter(
        x=pmt_x,
        y=pmt_y,
        mode='markers',
        marker=dict(size=12, color="green", symbol="circle-open", line=dict(width=2)),
        name="PMT Points",
        text=list(pmt_events.keys())
    ))

    fig.update_layout(
        title="Temperature vs Time",
        xaxis_title="Time (minutes)",
        yaxis_title="Temperature (°C)",
        template="plotly_white"
    )

    st.plotly_chart(fig, use_container_width=True)
