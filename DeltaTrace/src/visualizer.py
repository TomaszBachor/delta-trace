import plotly.express as px
import plotly.graph_objects as go
from loader import load_data

# Plotly express
def plot_speed(df):
    fig = px.line(
        df,
        x="distance", 
        y="speed",
        title="Speed Trace")
    fig.update_layout(
        xaxis_title="Distance (m)",
        yaxis_title="Speed (km/h)"
    )
    fig.show()

def plot_brake(df):
    fig = px.line(
        df,
        x="distance", 
        y="brake",
        title="Brake Trace")
    fig.update_layout(
        xaxis_title="Distance (m)",
        yaxis_title="Brake (%)"
    )
    fig.show()

def plot_throttle(df):
    fig = px.line(
        df,
        x="distance", 
        y="throttle",
        title="Throttle Trace")
    fig.update_layout(
        xaxis_title="Distance (m)",
        yaxis_title="Throttle (%)"
    )
    fig.show()

def plot_steering(df):
    fig = px.line(
        df,
        x="distance",
        y="steering",
        title="Steering Trace"
    )
    fig.update_layout(
        xaxis_title="Distance (m)",
        yaxis_title="Steering Angle (°)"
    )
    fig.show()

def plot_overview(df):
    fig = px.line(
        df,
        x="distance",
        y=["throttle", "brake"],
        title="Overview Trace"
    )
    fig.update_layout(
        xaxis_title="Distance (m)",
        yaxis_title="Telemetry Value (%)"
    )
    fig.show()



# Graph Objects
def graph_speed(df1, df2):
    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=df1["distance"],
        y=df1["speed"],
        mode="lines",
        name="Lap 1"
    ))

    fig.add_trace(go.Scatter(
        x=df2["distance"],
        y=df2["speed"],
        mode="lines",
        name="Lap 2"
    ))
    fig.update_layout(
        template="plotly_dark",
        title="Speed Comparison",
        xaxis_title="Distance (m)",
        yaxis_title="Speed (km/h)"
    )
    fig.show()

def graph_brake(df1, df2):
    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=df1["distance"],
        y=df1["brake"],
        mode="lines",
        name="Lap 1"
    ))

    fig.add_trace(go.Scatter(
        x=df2["distance"],
        y=df2["brake"],
        mode="lines",
        name="Lap 2"
    ))
    fig.update_layout(
        template="plotly_dark",
        title="Brake Comparison",
        xaxis_title="Distance (m)",
        yaxis_title="Brake (%)"
    )
    fig.show()

def graph_throttle(df1, df2):
    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=df1["distance"],
        y=df1["throttle"],
        mode="lines",
        name="Lap 1"
    ))

    fig.add_trace(go.Scatter(
        x=df2["distance"],
        y=df2["throttle"],
        mode="lines",
        name="Lap 2"
    ))
    fig.update_layout(
        template="plotly_dark",
        title="Throttle Comparison",
        xaxis_title="Distance (m)",
        yaxis_title="Throttle (%)"
    )
    fig.show()

def graph_sector_speed(sector1, sector2):

    start = sector1['distance'].iloc[0]
    end = sector1['distance'].iloc[-1]
    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=sector1["distance"],
        y=sector1["speed"],
        mode="lines",
        name="Lap 1"
    ))

    fig.add_trace(go.Scatter(
        x=sector2["distance"],
        y=sector2["speed"],
        mode="lines",
        name="Lap 2"
    ))

    fig.update_layout(
        template="plotly_dark",
        title=f"Sector {start}-{end}m Speed Comparison",
        xaxis_title="Distance (m)",
        yaxis_title="Speed (km/h)"
    )

    # fig.show()
    fig.write_html(f"../plots/speed_trace_sector_{start}_{end}.html")

def graph_sector_overview(sector1, sector2):

    start = sector1['distance'].iloc[0]
    end = sector1['distance'].iloc[-1]
    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=sector1["distance"],
        y=sector1["throttle"],
        mode="lines",
        name="Lap 1 throttle",
        line=dict(
        color="green",
        width=3,
        dash="dash"
    )
    ))

    fig.add_trace(go.Scatter(
        x=sector1["distance"],
        y=sector1["brake"],
        mode="lines",
        name="Lap 1 brake",
        line=dict(
        color="red",
        width=3,
        dash="dash"
    )
    ))

    fig.add_trace(go.Scatter(
        x=sector2["distance"],
        y=sector2["throttle"],
        mode="lines",
        name="Lap 2 throttle",
        line=dict(
        color="blue",
        width=3,
        # dash="dash"
    ),
    opacity=0.5
    ))

    fig.add_trace(go.Scatter(
        x=sector2["distance"],
        y=sector2["brake"],
        mode="lines",
        name="Lap 2 brake",
        line=dict(
        color="orange",
        width=3,
        # dash="dash"
    ),
    opacity=0.5
    ))

    fig.update_layout(
        template="plotly_dark",
        title=f"Sector {start}-{end}m Overview Comparison",
        xaxis_title="Distance (m)",
        yaxis_title="Telemetry Value (%)"
    )

    # fig.show()
    fig.write_html(f"../plots/sector_overview_{start}_{end}.html")