import streamlit as st
import numpy as np
import plotly.graph_objects as go


def mostrar_sdof():

    st.title("Vibración Libre de 1 GDL")

    # ======================================
    # ENTRADAS
    # ======================================

    st.markdown("## Parámetros del Sistema")

    col1, col2 = st.columns(2)

    with col1:

        m = st.number_input(
            "Masa m (kg)",
            min_value=0.001,
            value=10.0
        )

        k = st.number_input(
            "Rigidez k (N/m)",
            min_value=0.001,
            value=1000.0
        )

    with col2:

        x0 = st.number_input(
            "Posición inicial x₀ (m)",
            value=0.10
        )

        v0 = st.number_input(
            "Velocidad inicial v₀ (m/s)",
            value=0.00
        )

    calcular = st.button("Calcular")

    if not calcular:
        return

    # ======================================
    # CÁLCULOS
    # ======================================

    omega_n = np.sqrt(k / m)

    frecuencia_hz = omega_n / (2 * np.pi)

    periodo = 1 / frecuencia_hz

    tiempo = np.linspace(
        0,
        10,
        1000
    )

    respuesta = (
        x0 * np.cos(omega_n * tiempo)
        +
        (v0 / omega_n)
        * np.sin(omega_n * tiempo)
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

        st.subheader("Modelo Matemático")

        st.latex(
            r"m\ddot{x}+kx=0"
        )

        st.subheader("Frecuencia Natural")

        st.latex(
            r"\omega_n=\sqrt{\frac{k}{m}}"
        )

        st.subheader("Respuesta Temporal")

        st.latex(
            r"x(t)=x_0\cos(\omega_nt)+\frac{v_0}{\omega_n}\sin(\omega_nt)"
        )

        st.info(
            "La vibración libre ocurre cuando el sistema se mueve "
            "únicamente debido a sus condiciones iniciales."
        )

    # ======================================
    # DESARROLLO
    # ======================================

    with tab2:

        st.subheader("Paso 1: Sustitución")

        st.write(f"m = {m:.4f} kg")
        st.write(f"k = {k:.4f} N/m")

        st.latex(
            rf"\omega_n=\sqrt{{\frac{{{k:.4f}}}{{{m:.4f}}}}}"
        )

        st.latex(
            rf"\omega_n={omega_n:.4f}\ rad/s"
        )

        st.subheader("Paso 2: Frecuencia en Hz")

        st.latex(
            rf"f_n=\frac{{{omega_n:.4f}}}{{2\pi}}"
        )

        st.latex(
            rf"f_n={frecuencia_hz:.4f}\ Hz"
        )

        st.subheader("Paso 3: Período")

        st.latex(
            rf"T=\frac{{1}}{{{frecuencia_hz:.4f}}}"
        )

        st.latex(
            rf"T={periodo:.4f}\ s"
        )

    # ======================================
    # RESULTADOS
    # ======================================

    with tab3:

        c1, c2, c3 = st.columns(3)

        with c1:

            st.metric(
                "ωₙ (rad/s)",
                round(float(omega_n), 4)
            )

        with c2:

            st.metric(
                "fₙ (Hz)",
                round(float(frecuencia_hz), 4)
            )

        with c3:

            st.metric(
                "Periodo (s)",
                round(float(periodo), 4)
            )

    # ======================================
    # VISUALIZACIÓN
    # ======================================

    with tab4:

        fig = go.Figure()

        fig.add_trace(
            go.Scatter(
                x=tiempo,
                y=respuesta,
                mode="lines",
                name="x(t)"
            )
        )

        fig.update_layout(
            title="Respuesta Temporal",
            xaxis_title="Tiempo (s)",
            yaxis_title="Desplazamiento (m)",
            height=500
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )