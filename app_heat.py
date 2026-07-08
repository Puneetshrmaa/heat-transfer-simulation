import streamlit as st
import numpy as np
import plotly.express as px
import time

st.set_page_config(page_title="Thermal Process Simulation", layout="wide")

st.title("🎛️ High-Precision Heat Transfer & Cooling Simulation")
st.markdown("Optimizing mold cooling cycles using 2D Finite Difference Thermal Modeling.")

# Sidebar Controls
st.sidebar.header("Process Parameters")
grid_size = st.sidebar.slider("Grid Resolution (NxN)", 20, 50, 30)
initial_temp = st.sidebar.slider("Initial Melt Temp (°C)", 150, 300, 220)
mold_temp = st.sidebar.slider("Mold Wall Temp (°C)", 10, 80, 30)
thermal_diffusivity = st.sidebar.slider("Thermal Diffusivity (α)", 0.01, 0.5, 0.1)
sim_steps = st.sidebar.slider("Simulation Timesteps", 10, 200, 100)

if st.button("🚀 Run Cooling Simulation"):
    # Initialize 2D Grid
    T = np.ones((grid_size, grid_size)) * initial_temp
    # Boundary Conditions (Mold Walls)
    T[0, :] = mold_temp
    T[-1, :] = mold_temp
    T[:, 0] = mold_temp
    T[:, -1] = mold_temp
    
    status_text = st.empty()
    chart_placeholder = st.empty()
    
    # Finite Difference Method (FTCS) Loop
    for step in range(sim_steps):
        T_new = T.copy()
        # Heat Equation Update
        T_new[1:-1, 1:-1] = T[1:-1, 1:-1] + thermal_diffusivity * (
            T[2:, 1:-1] + T[:-2, 1:-1] + T[1:-1, 2:] + T[1:-1, :-2] - 4 * T[1:-1, 1:-1]
        )
        T = T_new
        
        # Live visual updates every few frames
        if step % 5 == 0 or step == sim_steps - 1:
            status_text.text(f"Simulating Core Temperature Decay... Step {step}/{sim_steps}")
            fig = px.imshow(T, color_continuous_scale='Jet', origin='lower',
                            labels=dict(color="Temp (°C)"), zmin=mold_temp, zmax=initial_temp)
            fig.update_layout(width=600, height=500)
            chart_placeholder.plotly_chart(fig, use_container_width=True)
            time.sleep(0.05)
            
    st.success(f"✅ Simulation Finished! Core Temperature cooled to {T[grid_size//2, grid_size//2]:.1f}°C")
    st.info("💡 Engineering Insight: Use these thermal profiles to determine the optimum mechanical ejection time, ensuring parts don't warp.")