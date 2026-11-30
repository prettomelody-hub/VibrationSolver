import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go


def mostrar_cuerda():

    st.title("Cuerda Vibrante")

    # ======================================
    # ENTRADAS
    # ======================================

    st.markdown("## Parámetros de la cuerda")

    col1, col2 = st.columns(2)

    with col1:

        L = st.number_input(
            "Longitud L (m)",
            min_value=0.001,
            value=1.0
        )

        T = st.number_input(
            "Tensión T (N)",
            min_value=0.001,
            value=100.0
        )

    with col2:

        rho = st.number_input(
            "Densidad lineal ρ (kg/m)",
            min_value=0.001,
            value=0.01
        )

        n_modos = st.slider(
            "Número de modos",
            1,
            10,
            5
        )

    calcular = st.button("Calcular Cuerda")

    if not calcular:
        return

    # ======================================
    # CÁLCULOS
    # ======================================

    c = np.sqrt(T / rho)

    x = np.linspace(
        0,
        L,
        500
    )

    datos = []

    for n in range(1, n_modos + 1):

        omega_n = (
            n * np.pi * c / L
        )

        frecuencia_hz = (
            omega_n / (2 * np.pi)
        )

        datos.append(
            {
                "Modo": n,
                "ωn (rad/s)": round(omega_n, 4),
                "fn (Hz)": round(frecuencia_hz, 4)
            }
        )

    # ======================================
    # PESTAÑAS
    # ======================================

    tab1, tab2, tab3, tab4 = st.tabs(
        [
            "📖 Teoría",
            "🧮 Desarrollo",
            "📊 Resultados",
            "🎬 Visualización"
        ]
    )

    # ======================================
    # TEORÍA
    # ======================================

    with tab1:

        st.subheader("Ecuación de Onda")

        st.latex(r"""
        \frac{\partial^2 w}{\partial x^2}
        =
        \frac{1}{c^2}
        \frac{\partial^2 w}{\partial t^2}
        """)

        st.subheader("Rapidez de Propagación")

        st.latex(r"""
        c=\sqrt{\frac{T}{\rho}}
        """)

        st.subheader("Frecuencias Naturales")

        st.latex(r"""
        \omega_n=
        \frac{n\pi c}{L}
        """)

        st.subheader("Funciones Modales")

        st.latex(r"""
        \phi_n(x)=
        \sin\left(
        \frac{n\pi x}{L}
        \right)
        """)

    # ======================================
    # DESARROLLO
    # ======================================

    with tab2:

        st.subheader("Datos Introducidos")

        st.write(f"Longitud L = {L:.4f} m")
        st.write(f"Tensión T = {T:.4f} N")
        st.write(f"Densidad lineal ρ = {rho:.4f} kg/m")

        st.markdown("---")

        st.subheader("Paso 1: Rapidez de propagación")

        st.latex(
            rf"c=\sqrt{{\frac{{{T:.4f}}}{{{rho:.4f}}}}}"
        )

        st.latex(
            rf"c={c:.4f}\ m/s"
        )

        st.markdown("---")

        st.subheader("Paso 2: Primeras frecuencias")

        for n in range(1, min(n_modos, 5) + 1):

            omega_n = (
                n * np.pi * c / L
            )

            st.latex(
                rf"\omega_{{{n}}}"
                rf"=\frac{{{n}\pi({c:.4f})}}{{{L:.4f}}}"
            )

            st.latex(
                rf"\omega_{{{n}}}"
                rf"={omega_n:.4f}\ rad/s"
            )

    # ======================================
    # RESULTADOS
    # ======================================

    with tab3:

        st.metric(
            "Rapidez de propagación c (m/s)",
            round(float(c), 4)
        )

        st.subheader(
            "Frecuencias Naturales"
        )

        st.dataframe(
            pd.DataFrame(datos),
            use_container_width=True
        )

        st.subheader("Interpretación")

        st.info(
            """
            • A mayor tensión, mayor rapidez de propagación.

            • A mayor longitud, menores frecuencias naturales.

            • Cada modo introduce un nodo adicional.

            • Los modos superiores vibran a frecuencias más altas.
            """
        )

    # ======================================
    # VISUALIZACIÓN
    # ======================================

    with tab4:

        modo = st.selectbox(
            "Seleccionar modo",
            [f"Modo {i}" for i in range(1, n_modos + 1)]
        )

        n = int(
            modo.split(" ")[1]
        )

        st.latex(
            rf"""
            \phi_{{{n}}}(x)
            =
            \sin\left(
            \frac{{{n}\pi x}}{{{L}}}
            \right)
            """
        )

        phi = np.sin(
            n * np.pi * x / L
        )

        fig = go.Figure()

        fig.add_trace(
            go.Scatter(
                x=x,
                y=phi,
                mode="lines",
                name=modo,
                line=dict(width=4)
            )
        )

        fig.update_layout(
            title=f"Función Modal - {modo}",
            xaxis_title="Posición x (m)",
            yaxis_title="φ(x)",
            height=500
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )