import streamlit as st
import numpy as np
from scipy.linalg import eig
import plotly.graph_objects as go

# =====================================================
# CONFIGURACIÓN GENERAL
# =====================================================

st.set_page_config(
    page_title="Vibration Solver",
    layout="wide"
)

# =====================================================
# SIDEBAR
# =====================================================

st.sidebar.title("⚙️ Vibration Solver")

seccion = st.sidebar.radio(
    "Seleccionar módulo",
    [
        "Inicio",
        "2 GDL",
        "3 GDL",
        "Cuerda Vibrante",
        "Barra Axial"
    ]
)

# =====================================================
# INICIO
# =====================================================

if seccion == "Inicio":

    st.title("Vibration Solver")

    st.subheader("Herramienta para Vibraciones Mecánicas")

    st.write("""
    Proyecto basado en:

    • Tema 4: Sistemas de múltiples grados de libertad

    • Tema 5: Vibración de medios continuos
    """)

# =====================================================
# SISTEMA 2 GDL
# =====================================================

if seccion == "2 GDL":

    st.title("Sistema de 2 Grados de Libertad")

    st.latex(r"M\ddot{x} + Kx = 0")

    st.markdown("---")

    col1, col2 = st.columns(2)

    # -----------------------------------------
    # MASAS
    # -----------------------------------------

    with col1:

        st.subheader("Masas")

        m1 = st.number_input(
            "m1 (kg)",
            value=10.0
        )

        m2 = st.number_input(
            "m2 (kg)",
            value=5.0
        )

    # -----------------------------------------
    # RIGIDECES
    # -----------------------------------------

    with col2:

        st.subheader("Rigideces")

        k1 = st.number_input(
            "k1 (N/m)",
            value=1000.0
        )

        k2 = st.number_input(
            "k2 (N/m)",
            value=800.0
        )

        k3 = st.number_input(
            "k3 (N/m)",
            value=1200.0
        )

    calcular = st.button("Calcular")

    # =================================================
    # CÁLCULOS
    # =================================================

    if calcular:

        # MATRIZ DE MASA

        M = np.array([
            [m1, 0],
            [0, m2]
        ])

        # MATRIZ DE RIGIDEZ

        K = np.array([
            [k1 + k2, -k2],
            [-k2, k2 + k3]
        ])

        # PROBLEMA DE EIGENVALORES

        valores, vectores = eig(
            np.linalg.inv(M) @ K
        )

        omega = np.sqrt(np.real(valores))

        frecuencia_hz = omega / (2 * np.pi)

        # =================================================
        # PESTAÑAS
        # =================================================

        tab1, tab2, tab3, tab4 = st.tabs([
            "Matrices",
            "Frecuencias",
            "Modos",
            "Visualización"
        ])

        # =================================================
        # MATRICES
        # =================================================

        with tab1:

            st.subheader("Matriz de Masa [M]")
            st.write(M)

            st.subheader("Matriz de Rigidez [K]")
            st.write(K)

        # =================================================
        # FRECUENCIAS
        # =================================================

        with tab2:

            st.subheader("Frecuencias Naturales")

            c1, c2 = st.columns(2)

            with c1:

                st.metric(
                    "ω₁ (rad/s)",
                    round(float(omega[0]), 3)
                )

                st.metric(
                    "f₁ (Hz)",
                    round(float(frecuencia_hz[0]), 3)
                )

            with c2:

                st.metric(
                    "ω₂ (rad/s)",
                    round(float(omega[1]), 3)
                )

                st.metric(
                    "f₂ (Hz)",
                    round(float(frecuencia_hz[1]), 3)
                )

        # =================================================
        # MODOS
        # =================================================

        with tab3:

            st.subheader("Matriz Modal Φ")

            st.write(vectores)

            st.subheader("Modo 1")

            st.write(vectores[:, 0])

            st.subheader("Modo 2")

            st.write(vectores[:, 1])

        # =================================================
        # VISUALIZACIÓN
        # =================================================

        with tab4:

            st.subheader("Visualización del Sistema")

            modo = st.selectbox(
                "Seleccionar modo",
                [
                    "Modo 1",
                    "Modo 2"
                ]
            )

            if modo == "Modo 1":
                y = vectores[:, 0]
            else:
                y = vectores[:, 1]

            escala = 2

            masa1 = escala * y[0]
            masa2 = escala * y[1]

            fig = go.Figure()

            # Resorte izquierdo

            fig.add_trace(
                go.Scatter(
                    x=[0, masa1],
                    y=[0, 0],
                    mode="lines",
                    line=dict(width=5)
                )
            )

            # Masa 1

            fig.add_trace(
                go.Scatter(
                    x=[masa1],
                    y=[0],
                    mode="markers+text",
                    text=["M1"],
                    textposition="top center",
                    marker=dict(size=40)
                )
            )

            # Resorte central

            fig.add_trace(
                go.Scatter(
                    x=[masa1, masa2],
                    y=[0, 0],
                    mode="lines",
                    line=dict(width=5)
                )
            )

            # Masa 2

            fig.add_trace(
                go.Scatter(
                    x=[masa2],
                    y=[0],
                    mode="markers+text",
                    text=["M2"],
                    textposition="top center",
                    marker=dict(size=40)
                )
            )

            fig.update_layout(
                title=f"Forma Modal - {modo}",
                showlegend=False,
                height=450,
                yaxis=dict(
                    visible=False
                )
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )
# =====================================================
# CUERDA VIBRANTE
# =====================================================

if seccion == "Cuerda Vibrante":

    st.title("Cuerda Vibrante")

    st.latex(r'''
    \frac{\partial^2 w}{\partial x^2}
    =
    \frac{1}{c^2}
    \frac{\partial^2 w}{\partial t^2}
    ''')

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:

        L = st.number_input(
            "Longitud L (m)",
            value=1.0,
            key="L_cuerda"
        )

        T = st.number_input(
            "Tensión T (N)",
            value=100.0,
            key="T_cuerda"
        )

    with col2:

        rho = st.number_input(
            "Densidad lineal ρ (kg/m)",
            value=0.01,
            key="rho_cuerda"
        )

        n_modos = st.slider(
            "Número de modos",
            1,
            10,
            5
        )

    calcular_cuerda = st.button(
        "Calcular Cuerda"
    )

    if calcular_cuerda:

        c = np.sqrt(T / rho)

        st.metric(
            "Rapidez de propagación (m/s)",
            round(float(c), 3)
        )

        x = np.linspace(0, L, 500)

        tabla = []

        fig = go.Figure()

        for n in range(1, n_modos + 1):

            phi = np.sin(
                n * np.pi * x / L
            )

            fig.add_trace(
                go.Scatter(
                    x=x,
                    y=phi,
                    name=f"Modo {n}"
                )
            )

            omega_n = (
                n * np.pi * c / L
            )

            frecuencia_hz = (
                omega_n / (2 * np.pi)
            )

            tabla.append(
                {
                    "Modo": n,
                    "ωn (rad/s)": round(omega_n, 3),
                    "fn (Hz)": round(frecuencia_hz, 3)
                }
            )

        st.subheader(
            "Frecuencias Naturales"
        )

        st.dataframe(tabla)

        fig.update_layout(
            title="Funciones Modales",
            xaxis_title="Posición x",
            yaxis_title="φ(x)"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )