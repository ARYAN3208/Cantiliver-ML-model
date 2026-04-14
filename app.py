import streamlit as st
import numpy as np
import joblib
import matplotlib.pyplot as plt

from physics import deflection_curve, bending_moment, shear_force
from visualization import plot_beam, plot_curve


# Load model
model = joblib.load("models/model.pkl")


# Page settings
st.set_page_config(layout="wide")


# Sidebar
st.sidebar.title("Beam Controls ⚙️")

L = st.sidebar.slider("Length (m)", 0.5, 5.0, 2.0)

P = st.sidebar.slider("Load (N)", 100, 5000, 1000)

E = st.sidebar.slider(
    "Young's Modulus (Pa)",
    1e10,
    2e11,
    2e11,
    format="%.2e"
)

I = st.sidebar.number_input(
    "Moment of Inertia (m⁴)",
    min_value=1e-8,
    max_value=1e-4,
    value=1e-6,
    format="%.6e"
)


# Beam axis
x = np.linspace(0, L, 200)


# Prediction
prediction = model.predict([[L, P, E, I]])[0]


# Header metrics row
colA, colB, colC = st.columns(3)

with colA:
    st.metric("Length (m)", round(L, 2))

with colB:
    st.metric("Load (N)", round(P, 2))

with colC:
    st.metric("Predicted Deflection (m)", round(prediction, 6))


# Tabs
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "Cantilever Diagram",
    "Deflection Curve",
    "Bending Moment",
    "Shear Force",
    "Material Comparison",
    "ML vs Theory"
])


# TAB 1 — LIVE CANTILEVER DIAGRAM
with tab1:

    y = deflection_curve(x, L, P, E, I)

    fig = plot_beam(x, y)

    st.pyplot(fig)


# TAB 2 — DEFLECTION CURVE
with tab2:

    y = deflection_curve(x, L, P, E, I)

    fig = plot_curve(x, y, "Deflection Curve")

    st.pyplot(fig)


# TAB 3 — BENDING MOMENT
with tab3:

    moment = bending_moment(x, L, P)

    fig = plot_curve(x, moment, "Bending Moment Diagram")

    st.pyplot(fig)


# TAB 4 — SHEAR FORCE
with tab4:

    shear = shear_force(x, P)

    fig = plot_curve(x, shear, "Shear Force Diagram")

    st.pyplot(fig)


# TAB 5 — MATERIAL COMPARISON
with tab5:

    steel = model.predict([[L, P, 2e11, I]])[0]
    aluminium = model.predict([[L, P, 7e10, I]])[0]
    silicon = model.predict([[L, P, 1.6e11, I]])[0]

    materials = ["Steel", "Aluminium", "Silicon"]
    values = [steel, aluminium, silicon]

    fig, ax = plt.subplots()

    ax.bar(materials, values)

    ax.set_ylabel("Deflection (m)")
    ax.set_title("Material Deflection Comparison")

    st.pyplot(fig)


# TAB 6 — ML vs THEORY
with tab6:

    theory = (P * L**3) / (3 * E * I)

    col1, col2 = st.columns(2)

    col1.metric("ML Prediction", round(prediction, 6))
    col2.metric("Theory Value", round(theory, 6))

    error = abs(prediction - theory)

    st.write("Prediction Error:", error)