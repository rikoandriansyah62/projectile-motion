import streamlit as st
import math as m
import pandas as pd

st.title("Projectile Motion Simulation")

st.write("This tool calculates the horizontal distance of a projectile for different launch angles.")

kecepatan_awal = st.number_input("Initial Velocity (m/s)", min_value=0.0)
kelipatan = st.number_input("Angle Increment (°)", min_value=1)

gravitasi = 9.8

angles = []
distances = []

max_distance = 0
max_angle = 0

if st.button("Run Simulation"):

    for angle in range(5, 86, int(kelipatan)):

        radian = angle * m.pi / 180
        x = (m.pow(kecepatan_awal,2) / gravitasi) * m.sin(2 * radian)

        angles.append(angle)
        distances.append(x)

        if x > max_distance:
            max_distance = x
            max_angle = angle

    data = pd.DataFrame({
        "Angle (°)": angles,
        "Distance (m)": distances
    })

    st.subheader("Simulation Results")

    st.table(data)

    st.subheader("Distance vs Angle Graph")

    st.line_chart(data.set_index("Angle (°)"))

    st.success(f"Maximum distance = {max_distance:.2f} m at {max_angle}°")