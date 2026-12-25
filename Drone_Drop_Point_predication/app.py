import streamlit as st
import joblib
import pandas as pd
import numpy as np
import plotly.graph_objects as go

# Load trained model
model = joblib.load("best_drone_model.pkl")

st.set_page_config(
    page_title="Drone Drop Point Simulator",
    page_icon="🚁",
    layout="wide"
)

st.title("🚁 Drone Drop-Point Simulator")
st.caption("Educational 2D package delivery simulation")

# ---------------- SIDEBAR CONTROLS ----------------

st.sidebar.header("Simulation Controls")

height = st.sidebar.slider(
    "Height (m)", 10, 100, 50
)

velocity = st.sidebar.slider(
    "Drone Speed (m/s)", 5, 30, 15
)

box_weight = st.sidebar.slider(
    "Box Mass (kg)", 0.5, 15.0, 2.0
)

wind_direction_name = st.sidebar.radio(
    "Wind Direction",
    ["Headwind", "Tailwind"]
)

wind_direction = (
    180 if wind_direction_name == "Headwind" else 0
)

wind_speed = st.sidebar.slider(
    "Wind Speed (m/s)", 0, 15, 5
)

target_x = st.sidebar.slider(
    "Target X (m)", 50, 500, 120
)

release_x = st.sidebar.slider(
    "Release X (m)", 0, 450, 80
)

# ---------------- MODEL PREDICTION ----------------

input_data = pd.DataFrame(
    [[height, velocity, wind_speed,
      wind_direction, box_weight]],
    columns=[
        "height",
        "velocity",
        "wind_speed",
        "wind_direction",
        "box_weight"
    ]
)

predicted_lead = float(model.predict(input_data)[0])

landing_x = release_x + predicted_lead
miss_distance = abs(target_x - landing_x)

# ---------------- METRICS ----------------

st.subheader("Simulation Results")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Predicted Lead", f"{predicted_lead:.2f} m")
c2.metric("Landing X", f"{landing_x:.2f} m")
c3.metric("Miss Distance", f"{miss_distance:.2f} m")
c4.metric("Wind", f"{wind_speed} m/s")

st.divider()

# ---------------- ANIMATION ----------------

st.subheader("2D Drone Flight Simulation")

if st.button("▶ Start Simulation", type="primary"):

    # Animation frames
    total_frames = 40
    frames = []

    # Approximate visual path for educational animation
    u_values = np.linspace(0, 1, total_frames)

    box_x = release_x + predicted_lead * u_values
    box_y = height * (1 - u_values) ** 2

    # Drone moves toward release point, then continues forward
    drone_end_x = release_x + max(10, velocity)

    drone_x = np.linspace(0, drone_end_x, total_frames)
    drone_y = np.full(total_frames, height)

    for i in range(total_frames):

        # Before release: box stays attached to drone
        if i < 12:
            package_x = drone_x[i]
            package_y = height - 3
        else:
            # After release: package follows predicted path
            j = min(
                total_frames - 1,
                int((i - 12) / (total_frames - 13)
                    * (total_frames - 1))
            )
            package_x = box_x[j]
            package_y = box_y[j]

        frames.append(
            go.Frame(
                data=[
                    go.Scatter(
                        x=[drone_x[i]],
                        y=[drone_y[i]],
                        mode="markers+text",
                        marker=dict(size=28, symbol="triangle-up"),
                        text=["🚁"],
                        textposition="top center",
                        name="Drone"
                    ),
                    go.Scatter(
                        x=[package_x],
                        y=[package_y],
                        mode="markers+text",
                        marker=dict(size=14, symbol="square"),
                        text=["📦"],
                        textposition="bottom center",
                        name="Package"
                    )
                ],
                name=str(i)
            )
        )

    fig = go.Figure(
        data=[
            go.Scatter(
                x=[0, landing_x],
                y=[height, 0],
                mode="lines",
                line=dict(width=3, dash="dash"),
                name="Predicted Path"
            ),
            go.Scatter(
                x=[0],
                y=[height],
                mode="markers+text",
                marker=dict(size=28, symbol="triangle-up"),
                text=["🚁"],
                name="Drone"
            ),
            go.Scatter(
                x=[0],
                y=[height - 3],
                mode="markers+text",
                marker=dict(size=14, symbol="square"),
                text=["📦"],
                name="Package"
            ),
            go.Scatter(
                x=[target_x],
                y=[0],
                mode="markers+text",
                marker=dict(size=18, symbol="triangle-up"),
                text=["TARGET"],
                textposition="bottom center",
                name="Target"
            ),
            go.Scatter(
                x=[landing_x],
                y=[0],
                mode="markers+text",
                marker=dict(size=13, symbol="circle"),
                text=["LANDING"],
                textposition="top center",
                name="Landing Point"
            )
        ],
        frames=frames
    )

    fig.update_layout(
        height=550,
        xaxis_title="Horizontal Distance (m)",
        yaxis_title="Height (m)",
        title="Drone Carrying Package and Drop Animation",
        xaxis=dict(range=[
            min(0, landing_x, target_x) - 10,
            max(landing_x, target_x, drone_end_x) + 30
        ]),
        yaxis=dict(range=[-8, height + 20]),
        updatemenus=[
            dict(
                type="buttons",
                showactive=False,
                buttons=[
                    dict(
                        label="▶ Play",
                        method="animate",
                        args=[
                            None,
                            dict(
                                frame=dict(duration=100, redraw=True),
                                transition=dict(duration=0),
                                fromcurrent=True,
                                mode="immediate"
                            )
                        ]
                    ),
                    dict(
                        label="↺ Restart",
                        method="animate",
                        args=[
                            [None],
                            dict(
                                frame=dict(duration=0, redraw=True),
                                transition=dict(duration=0),
                                mode="immediate"
                            )
                        ]
                    )
                ]
            )
        ]
    )

    st.plotly_chart(fig, use_container_width=True)

    st.success("Simulation animation created!")

    st.write(
        f"Predicted landing position: {landing_x:.2f} meters"
    )

    st.write(
        f"Distance from target: {miss_distance:.2f} meters"
    )

st.divider()

st.subheader("Model Information")

st.write(
    "The application uses the trained Machine Learning "
    "model to estimate package landing distance."
)

st.warning(
    "Educational simulation only. The animation is illustrative "
    "and is not validated for real-world drone operation."
)