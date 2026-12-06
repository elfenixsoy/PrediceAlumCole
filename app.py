# -*- coding: utf-8 -*-
"""
Observatorio Educativo & Predictivo ESCALE Nuñoa (2015–2028)
Implementado 100% en Python (Streamlit + Pandas + NumPy + Plotly) para Stlite / GitHub Pages
Autor: Ing. Julio Cesar Carpio Ticona
"""

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from data_escale import COLEGIOS, PERIODO_HISTORICO, PERIODO_PROYECTADO

st.set_page_config(
    page_title="Observatorio ESCALE Nuñoa (2015–2028) | Python + Plotly",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Estilos personalizados para barra superior limpia y cajas de interpretación académica
st.markdown(
    """
    <style>
      .block-container {
        padding-top: 1.2rem;
        padding-bottom: 2rem;
        max-width: 1400px;
      }
      .top-banner {
        background: linear-gradient(135deg, #1e3a8a 0%, #2563eb 100%);
        color: #ffffff;
        padding: 1rem 1.4rem;
        border-radius: 12px;
        margin-bottom: 1rem;
      }
      .top-banner h1 {
        font-size: 1.45rem;
        margin: 0 0 0.2rem 0;
        font-weight: 800;
      }
      .top-banner p {
        margin: 0;
        font-size: 0.88rem;
        opacity: 0.92;
      }
      .acad-box {
        background-color: rgba(37, 99, 235, 0.08);
        border-left: 4px solid #2563eb;
        padding: 0.85rem 1rem;
        border-radius: 8px;
        margin-top: 0.5rem;
        margin-bottom: 1rem;
        font-size: 0.9rem;
        line-height: 1.55;
      }
      .acad-title {
        font-weight: 700;
        color: #1d4ed8;
        text-transform: uppercase;
        font-size: 0.78rem;
        letter-spacing: 0.04em;
        display: block;
        margin-bottom: 0.25rem;
      }
    </style>
    """,
    unsafe_allow_html=True,
)


def compute_school_model(colegio: dict, weight_recent: float = 0.60, scenario: str = "base") -> dict:
    """Calcula tasas de transición intergrado, proyección 2027-2028, deserción aparente e indicadores."""
    h = colegio["historico"]
    n_years = len(PERIODO_HISTORICO)

    t12, t23, t34, t45 = [], [], [], []
    for i in range(n_years - 1):
        if h["total"][i] is not None and h["total"][i + 1] is not None:
            t12.append(h["g2"][i + 1] / h["g1"][i])
            t23.append(h["g3"][i + 1] / h["g2"][i])
            t34.append(h["g4"][i + 1] / h["g3"][i])
            t45.append(h["g5"][i + 1] / h["g4"][i])

    def blend_ratio(arr):
        rec = arr[-3:]
        val = weight_recent * float(np.mean(rec)) + (1.0 - weight_recent) * float(np.mean(arr))
        return min(val, 1.03)

    r12 = blend_ratio(t12)
    r23 = blend_ratio(t23)
    r34 = blend_ratio(t34)
    r45 = blend_ratio(t45)

    # Tendencia lineal reciente en 1° grado (2023-2026)
    g1_recent = np.array([h["g1"][8], h["g1"][9], h["g1"][10], h["g1"][11]], dtype=float)
    x_recent = np.array([2023, 2024, 2025, 2026], dtype=float)
    slope_1g = float(np.polyfit(x_recent, g1_recent, 1)[0])

    factor = 1.10 if scenario == "optimista" else (0.90 if scenario == "pesimista" else 1.00)

    g1_2027 = max(4, int(round((h["g1"][11] + 0.5 * slope_1g) * factor)))
    g1_2028 = max(4, int(round((g1_2027 + 0.5 * slope_1g) * factor)))

    g2_2027 = int(round(h["g1"][11] * r12))
    g3_2027 = int(round(h["g2"][11] * r23))
    g4_2027 = int(round(h["g3"][11] * r34))
    g5_2027 = int(round(h["g4"][11] * r45))
    total_2027 = g1_2027 + g2_2027 + g3_2027 + g4_2027 + g5_2027

    base_2026_1_4 = h["g1"][11] + h["g2"][11] + h["g3"][11] + h["g4"][11]
    drop_2027 = max(0, base_2026_1_4 - (g2_2027 + g3_2027 + g4_2027 + g5_2027))

    g2_2028 = int(round(g1_2027 * r12))
    g3_2028 = int(round(g2_2027 * r23))
    g4_2028 = int(round(g3_2027 * r34))
    g5_2028 = int(round(g4_2027 * r45))
    total_2028 = g1_2028 + g2_2028 + g3_2028 + g4_2028 + g5_2028

    base_2027_1_4 = g1_2027 + g2_2027 + g3_2027 + g4_2027
    drop_2028 = max(0, base_2027_1_4 - (g2_2028 + g3_2028 + g4_2028 + g5_2028))

    cohort_pairs = [
        (0, 4, "2015–2019"),
        (1, 5, "2016–2020"),
        (2, 6, "2017–2021"),
        (4, 8, "2019–2023"),
        (5, 9, "2020–2024"),
        (6, 10, "2021–2025"),
        (7, 11, "2022–2026"),
    ]
    cohortes_5a = {}
    for i_start, i_end, label in cohort_pairs:
        s_val = h["g1"][i_start]
        e_val = h["g5"][i_end]
        if s_val is None or e_val is None:
            cohortes_5a[label] = "N/D (2022)"
        else:
            diff = s_val - e_val
            pct = (diff / s_val) * 100.0
            sign = f"-{diff}" if diff > 0 else (f"+{abs(diff)}" if diff < 0 else "0")
            cohortes_5a[label] = f"{s_val}→{e_val} ({sign} / {pct:.1f}%)"

    return {
        "id": colegio["id"],
        "nombre": colegio["nombre"],
        "nombre_corto": colegio["nombre_corto"],
        "area": colegio["area"],
        "total_2015": h["total"][0],
        "total_2026": h["total"][11],
        "base_2026_1_4": base_2026_1_4,
        "grades_2026": [h["g1"][11], h["g2"][11], h["g3"][11], h["g4"][11], h["g5"][11]],
        "grades_2027": [g1_2027, g2_2027, g3_2027, g4_2027, g5_2027],
        "grades_2028": [g1_2028, g2_2028, g3_2028, g4_2028, g5_2028],
        "total_2027": total_2027,
        "total_2028": total_2028,
        "drop_2027": drop_2027,
        "drop_2028": drop_2028,
        "rate_drop_2027": (drop_2027 / base_2026_1_4) * 100.0,
        "rate_drop_2028": (drop_2028 / base_2027_1_4) * 100.0,
        "ratios": [r12 * 100.0, r23 * 100.0, r34 * 100.0, r45 * 100.0],
        "historico_total": h["total"],
        "docentes_series": h["docentes"],
        "secciones_series": h["secciones"],
        "docentes_2015": h["docentes"][0],
        "docentes_2026": h["docentes"][11],
        "secciones_2015": h["secciones"][0],
        "secciones_2026": h["secciones"][11],
        "sec_grados_2026": h["sec_grados_2026"],
        "rad_2026": round(h["total"][11] / h["docentes"][11], 1),
        "cas_2026": round(h["total"][11] / h["secciones"][11], 1),
        "cas_2028": round(total_2028 / h["secciones"][11], 1),
        "cohortes_5a": cohortes_5a,
    }


def render_academic_box(title: str, html_body: str):
    st.markdown(
        f'<div class="acad-box"><span class="acad-title">{title}</span>{html_body}</div>',
        unsafe_allow_html=True,
    )


# ==============================================================================
# CABECERA Y MENÚ DE SELECCIÓN EN LA PARTE SUPERIOR
# ==============================================================================
st.markdown(
    """
    <div class="top-banner">
      <h1>📊 Observatorio Educativo &amp; Predictivo ESCALE Nuñoa (2015–2028)</h1>
      <p>Motor Python (Pandas + NumPy + Plotly) ejecutándose 100% en navegador · UGEL Melgar · Distrito de Nuñoa, Puno</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# Menú superior de selección (Colegio, Escenario y Ponderación)
col_sel1, col_sel2, col_sel3 = st.columns([2.2, 1.4, 1.4])

with col_sel1:
    school_options = {
        "ALL": "📊 Consolidado Distrital (4 II.EE. Secundarias de Nuñoa)",
        "tupac-amaru": "🏫 IE Túpac Amaru (Cód. Mod. 0239517 · Urbana)",
        "domingo-savio": "🏫 IE Domingo Savio (Cód. Mod. 1580182 · Urbana)",
        "tecnico-industrial": "🏫 IE Técnico Industrial Nuñoa (Cód. Mod. 1025055 · Urbana)",
        "pasanacollo": "🏫 IE Pasanacollo (Cód. Mod. 1580646 · Rural)",
    }
    selected_id = st.selectbox(
        "🏫 Seleccionar Unidad de Análisis:",
        options=list(school_options.keys()),
        format_func=lambda k: school_options[k],
    )

with col_sel2:
    scenario_options = {
        "base": "Base (Tendencia Amortiguada)",
        "optimista": "Optimista (+10% ingreso 1°G)",
        "pesimista": "Crítico (-10% contracción 1°G)",
    }
    scenario = st.selectbox(
        "📈 Escenario de Captación 1° Grado:",
        options=list(scenario_options.keys()),
        format_func=lambda k: scenario_options[k],
    )

with col_sel3:
    weight_pct = st.slider(
        "⚖️ Peso Periodo Reciente (2023–2026):",
        min_value=0,
        max_value=100,
        value=60,
        step=10,
        format="%d%%",
    )

weight_recent = weight_pct / 100.0

# Ejecutar cálculos estadísticos
all_models = [compute_school_model(c, weight_recent, scenario) for c in COLEGIOS]
is_consolidated = selected_id == "ALL"
active_models = all_models if is_consolidated else [m for m in all_models if m["id"] == selected_id]

# ==============================================================================
# TARJETAS DE INDICADORES CLAVE (KPIs)
# ==============================================================================
sum_2015 = sum(m["total_2015"] for m in active_models)
sum_2026 = sum(m["total_2026"] for m in active_models)
sum_2027 = sum(m["total_2027"] for m in active_models)
sum_2028 = sum(m["total_2028"] for m in active_models)
sum_drop_27 = sum(m["drop_2027"] for m in active_models)
sum_drop_28 = sum(m["drop_2028"] for m in active_models)
sum_doc_26 = sum(m["docentes_2026"] for m in active_models)
sum_sec_26 = sum(m["secciones_2026"] for m in active_models)

pct_hist = ((sum_2026 - sum_2015) / sum_2015) * 100.0
diff_26_28 = sum_2028 - sum_2026
pct_26_28 = (diff_26_28 / sum_2026) * 100.0

k1, k2, k3, k4, k5 = st.columns(5)
k1.metric("Matrícula Real 2026", f"{sum_2026:,}", f"{pct_hist:.1f}% vs 2015 ({sum_2015:,})")
k2.metric("Proyección 2027 → 2028", f"{sum_2027} → {sum_2028}", f"{diff_26_28:+d} alum. ({pct_26_28:.1f}%)")
k3.metric("Deserción Proy. (26→27 | 27→28)", f"{sum_drop_27} | {sum_drop_28}", f"Bienal: {sum_drop_27 + sum_drop_28} alum.")
k4.metric("Dotación Docente 2026", f"{sum_doc_26} doc.", f"{sum_2026 / sum_doc_26:.1f} alum/docente")
k5.metric("Secciones Activas 2026", f"{sum_sec_26} sec.", f"{sum_2026 / sum_sec_26:.1f} alum/aula")

st.divider()

# ==============================================================================
# PESTAÑAS DE NAVEGACIÓN SUPERIORES
# ==============================================================================
tab1, tab2, tab3, tab4 = st.tabs(
    [
        "1. Matrícula & Proyección (2015–2028)",
        "2. Deserción & Cohortes Quinquenales",
        "3. Docentes, Secciones & Eficiencia",
        "4. Fichas Técnicas & Metodología",
    ]
)

years_all = PERIODO_HISTORICO + PERIODO_PROYECTADO

# ------------------------------------------------------------------------------
# MÓDULO 1: MATRÍCULA Y PROYECCIÓN
# ------------------------------------------------------------------------------
with tab1:
    c_left, c_right = st.columns(2)

    with c_left:
        st.subheader("Gráfico 1: Serie Histórica (2015–2026) y Pronóstico (2027–2028)")
        fig1 = go.Figure()
        colors = ["#2563eb", "#dc2626", "#d97706", "#0d9488"]
        for idx, m in enumerate(active_models):
            y_vals = m["historico_total"] + [m["total_2027"], m["total_2028"]]
            fig1.add_trace(
                go.Scatter(
                    x=years_all,
                    y=y_vals,
                    mode="lines+markers",
                    name=m["nombre_corto"],
                    line=dict(width=3, color=colors[idx % len(colors)]),
                    marker=dict(size=6),
                )
            )
        fig1.add_vline(x=2026, line_dash="dash", line_color="#d97706", annotation_text="Inicio Proyección")
        fig1.update_layout(
            height=370,
            margin=dict(l=20, r=20, t=30, b=20),
            legend=dict(orientation="h", yanchor="bottom", y=-0.25),
            xaxis=dict(dtick=1),
            yaxis_title="Estudiantes Matriculados",
        )
        st.plotly_chart(fig1, use_container_width=True)

        if is_consolidated:
            render_academic_box(
                "Interpretación Académica — Serie Histórica y Pronóstico Distrital",
                f"Entre 2015 y 2026, la matrícula secundaria consolidada de Nuñoa registró una contracción del "
                f"<strong>45.5 %</strong> (de 1,125 a {sum_2026} estudiantes), explicada principalmente por el ajuste "
                f"demográfico en la IE Túpac Amaru (-58.0 %). Para <strong>2027–2028</strong> se proyecta una desaceleración "
                f"de la caída hacia <strong>{sum_2027}</strong> y <strong>{sum_2028}</strong> estudiantes.",
            )
        else:
            m0 = active_models[0]
            render_academic_box(
                f"Interpretación Académica — {m0['nombre']}",
                f"La {m0['nombre']} ({m0['area']}) muestra una variación histórica de <strong>{pct_hist:.1f}%</strong> "
                f"entre 2015 ({m0['total_2015']}) y 2026 ({m0['total_2026']}). El modelo proyecta "
                f"<strong>{m0['total_2027']} alumnos en 2027</strong> y <strong>{m0['total_2028']} en 2028</strong>.",
            )

    with c_right:
        st.subheader("Gráfico 2: Estructura por Grado (2026 Real vs. 2027–2028 Proy.)")
        grados_labels = ["1° Grado", "2° Grado", "3° Grado", "4° Grado", "5° Grado"]
        g26 = [sum(m["grades_2026"][i] for m in active_models) for i in range(5)]
        g27 = [sum(m["grades_2027"][i] for m in active_models) for i in range(5)]
        g28 = [sum(m["grades_2028"][i] for m in active_models) for i in range(5)]

        fig2 = go.Figure(
            data=[
                go.Bar(name="2026 (Real)", x=grados_labels, y=g26, marker_color="#64748b"),
                go.Bar(name="2027 (Proy.)", x=grados_labels, y=g27, marker_color="#2563eb"),
                go.Bar(name="2028 (Proy.)", x=grados_labels, y=g28, marker_color="#0d9488"),
            ]
        )
        fig2.update_layout(
            barmode="group",
            height=370,
            margin=dict(l=20, r=20, t=30, b=20),
            legend=dict(orientation="h", yanchor="bottom", y=-0.25),
            yaxis_title="Estudiantes",
        )
        st.plotly_chart(fig2, use_container_width=True)

        if is_consolidated:
            render_academic_box(
                "Interpretación Académica — Pirámide Escolar por Grados",
                "Se evidencia un <strong>estrechamiento progresivo en la base (1° grado)</strong> frente a una mayor "
                "concentración en 4° y 5° grado durante 2027. Al egresar las cohortes superiores en 2028 y ser "
                "reemplazadas por ingresos menores, se produce el descenso escalonado de la matrícula distrital.",
            )
        else:
            m0 = active_models[0]
            max_g_idx = int(np.argmax(m0["grades_2026"]))
            render_academic_box(
                f"Interpretación Académica — Distribución por Grados ({m0['nombre_corto']})",
                f"En 2026, el mayor volumen estudiantil se concentra en <strong>{grados_labels[max_g_idx]} "
                f"({m0['grades_2026'][max_g_idx]} alumnos)</strong>. El ingreso proyectado en 1° grado "
                f"({m0['grades_2027'][0]} en 2027 y {m0['grades_2028'][0]} en 2028) condiciona la escala futura del plantel.",
            )

    st.subheader("Tabla 1: Matriz Detallada de Matrícula por Grado y Proyección (2026–2028)")
    rows_t1 = []
    for m in active_models:
        rows_t1.append(
            {
                "Institución Educativa": m["nombre"],
                "Ámbito": m["area"],
                "2026 Real": m["total_2026"],
                "2027 (1°G)": m["grades_2027"][0],
                "2027 (2°G)": m["grades_2027"][1],
                "2027 (3°G)": m["grades_2027"][2],
                "2027 (4°G)": m["grades_2027"][3],
                "2027 (5°G)": m["grades_2027"][4],
                "Total 2027": m["total_2027"],
                "Deserción 26→27": f"{m['drop_2027']} ({m['rate_drop_2027']:.1f}%)",
                "Total 2028": m["total_2028"],
                "Deserción 27→28": f"{m['drop_2028']} ({m['rate_drop_2028']:.1f}%)",
            }
        )
    df_t1 = pd.DataFrame(rows_t1)
    st.dataframe(df_t1, use_container_width=True, hide_index=True)

    csv_bytes = df_t1.to_csv(index=False).encode("utf-8-sig")
    st.download_button(
        label="⬇️ Descargar Matriz de Proyección (CSV)",
        data=csv_bytes,
        file_name=f"proyeccion_escale_nunoa_{scenario}.csv",
        mime="text/csv",
    )

    render_academic_box(
        "Interpretación Académica — Balance de Flujo y Deserción Aparente",
        "La IE Túpac Amaru concentra el <strong>41.8 %</strong> de la matrícula secundaria distrital en 2026 (256 alumnos) "
        "y lidera el volumen absoluto de deserción aparente proyectada. Por su parte, Técnico Industrial Nuñoa y "
        "Pasanacollo enfrentan la mayor contracción relativa hacia 2028 debido al reducido ingreso proyectado en 1° grado.",
    )

# ------------------------------------------------------------------------------
# MÓDULO 2: DESERCIÓN Y COHORTES
# ------------------------------------------------------------------------------
with tab2:
    c_d1, c_d2 = st.columns(2)

    with c_d1:
        st.subheader("Gráfico 3: Deserción Aparente Proyectada (2026→2027 y 2027→2028)")
        fig3 = go.Figure(
            data=[
                go.Bar(
                    name="Deserción 2026 → 2027",
                    x=[m["nombre_corto"] for m in active_models],
                    y=[m["drop_2027"] for m in active_models],
                    text=[m["drop_2027"] for m in active_models],
                    textposition="outside",
                    marker_color="#d97706",
                ),
                go.Bar(
                    name="Deserción 2027 → 2028",
                    x=[m["nombre_corto"] for m in active_models],
                    y=[m["drop_2028"] for m in active_models],
                    text=[m["drop_2028"] for m in active_models],
                    textposition="outside",
                    marker_color="#dc2626",
                ),
            ]
        )
        fig3.update_layout(
            barmode="group",
            height=370,
            margin=dict(l=20, r=20, t=30, b=20),
            legend=dict(orientation="h", yanchor="bottom", y=-0.25),
            yaxis_title="Estudiantes Perdidos",
        )
        st.plotly_chart(fig3, use_container_width=True)

        render_academic_box(
            "Interpretación Académica — Dinámica de Abandono Interanual",
            f"El modelo proyecta una pérdida neta de <strong>{sum_drop_27} estudiantes</strong> en la transición 2026→2027 "
            f"y de <strong>{sum_drop_28} estudiantes</strong> en 2027→2028. Esta merma responde principalmente a migración "
            f"familiar hacia centros urbanos mayores (Ayaviri, Juliaca) y transición laboral agropecuaria en zonas rurales.",
        )

    with c_d2:
        st.subheader("Gráfico 4: Tasa de Retención Intergrado (%)")
        trans_cats = ["1° → 2° Grado", "2° → 3° Grado", "3° → 4° Grado", "4° → 5° Grado"]
        fig4 = go.Figure()
        for idx, m in enumerate(active_models):
            fig4.add_trace(
                go.Scatterpolar(
                    r=[round(r, 1) for r in m["ratios"]],
                    theta=trans_cats,
                    fill="toself",
                    name=m["nombre_corto"],
                )
            )
        fig4.update_layout(
            polar=dict(radialaxis=dict(visible=True, range=[80, 105])),
            height=370,
            margin=dict(l=30, r=30, t=30, b=20),
            legend=dict(orientation="h", yanchor="bottom", y=-0.25),
        )
        st.plotly_chart(fig4, use_container_width=True)

        render_academic_box(
            "Interpretación Académica — Puntos Críticos de Retención Curricular",
            "Los principales cuellos de botella ocurren en el <strong>tránsito de adaptación (1° → 2° grado)</strong>, "
            "donde Túpac Amaru y Técnico Industrial pierden entre 8 % y 9 % de su cohorte, y en el tramo final "
            "(<strong>4° → 5° grado</strong>).",
        )

    st.subheader("Tabla 2: Trazabilidad de Cohortes Quinquenales (1° Grado → 5° Grado)")
    rows_t2 = []
    for m in active_models:
        row = {"Institución Educativa": m["nombre"]}
        row.update(m["cohortes_5a"])
        rows_t2.append(row)
    st.dataframe(pd.DataFrame(rows_t2), use_container_width=True, hide_index=True)

    render_academic_box(
        "Interpretación Académica — Eficiencia Terminal por Cohortes (5 Años)",
        "Las cohortes que atravesaron el periodo de emergencia sanitaria (2016–2020 y 2020–2024) sufrieron pérdidas "
        "acumuladas de entre <strong>16 % y 31 %</strong> en colegios urbanos. En la cohorte más reciente (2022–2026), "
        "Domingo Savio registra una merma quinquenal del 23.9 % (de 46 a 35 alumnos).",
    )

# ------------------------------------------------------------------------------
# MÓDULO 3: DOCENTES Y SECCIONES
# ------------------------------------------------------------------------------
with tab3:
    c_r1, c_r2 = st.columns(2)

    with c_r1:
        st.subheader("Gráfico 5: Evolución de Docentes y Secciones (2015–2026)")
        doc_hist = []
        sec_hist = []
        for idx in range(len(PERIODO_HISTORICO)):
            d_vals = [m["docentes_series"][idx] for m in active_models if m["docentes_series"][idx] is not None]
            s_vals = [m["secciones_series"][idx] for m in active_models if m["secciones_series"][idx] is not None]
            doc_hist.append(sum(d_vals) if d_vals else None)
            sec_hist.append(sum(s_vals) if s_vals else None)

        fig5 = go.Figure(
            data=[
                go.Bar(name="Total Docentes", x=PERIODO_HISTORICO, y=doc_hist, marker_color="#4f46e5"),
                go.Scatter(
                    name="Total Secciones",
                    x=PERIODO_HISTORICO,
                    y=sec_hist,
                    mode="lines+markers",
                    line=dict(width=3, color="#0d9488"),
                ),
            ]
        )
        fig5.update_layout(
            height=370,
            margin=dict(l=20, r=20, t=30, b=20),
            legend=dict(orientation="h", yanchor="bottom", y=-0.25),
            xaxis=dict(dtick=1),
        )
        st.plotly_chart(fig5, use_container_width=True)

        render_academic_box(
            "Interpretación Académica — Capacidad Instalada Docente y Secciones",
            "A pesar de la caída del 45.5 % en el alumnado desde 2015, la planta docente distrital creció de "
            "<strong>86 a 98 docentes (+14.0 %)</strong> y las secciones se mantuvieron estables (47 en 2015 vs. 44 en 2026) "
            "debido a los requerimientos mínimos por especialidad curricular en educación secundaria.",
        )

    with c_r2:
        st.subheader("Gráfico 6: Ratio Alumno/Docente y Carga por Sección (2015–2026)")
        rad_hist = []
        cas_hist = []
        for idx in range(len(PERIODO_HISTORICO)):
            m_vals = [m["historico_total"][idx] for m in active_models if m["historico_total"][idx] is not None]
            d_vals = [m["docentes_series"][idx] for m in active_models if m["docentes_series"][idx] is not None]
            s_vals = [m["secciones_series"][idx] for m in active_models if m["secciones_series"][idx] is not None]
            rad_hist.append(round(sum(m_vals) / sum(d_vals), 1) if (m_vals and d_vals) else None)
            cas_hist.append(round(sum(m_vals) / sum(s_vals), 1) if (m_vals and s_vals) else None)

        fig6 = go.Figure(
            data=[
                go.Scatter(
                    name="Carga por Sección (Alumnos/Aula)",
                    x=PERIODO_HISTORICO,
                    y=cas_hist,
                    fill="tozeroy",
                    line=dict(width=2.5, color="#2563eb"),
                ),
                go.Scatter(
                    name="Ratio Alumno/Docente (RAD)",
                    x=PERIODO_HISTORICO,
                    y=rad_hist,
                    fill="tozeroy",
                    line=dict(width=2.5, color="#d97706"),
                ),
            ]
        )
        fig6.update_layout(
            height=370,
            margin=dict(l=20, r=20, t=30, b=20),
            legend=dict(orientation="h", yanchor="bottom", y=-0.25),
            xaxis=dict(dtick=1),
        )
        st.plotly_chart(fig6, use_container_width=True)

        render_academic_box(
            "Interpretación Académica — Eficiencia y Atención Pedagógica",
            "La reducción de la carga por aula (de <strong>23.9 a 13.9 alumnos/sección</strong>) y del ratio alumno/docente "
            "(de <strong>13.1 a 6.3 alumnos/docente</strong>) favorece la tutoría personalizada, aunque plantea retos de "
            "eficiencia presupuestal en aulas con menos de 12 estudiantes.",
        )

    st.subheader("Tabla 3: Comparativo de Docentes, Secciones y Carga por Aula (2015 vs. 2026–2028)")
    rows_t3 = []
    for m in active_models:
        diff_doc = m["docentes_2026"] - m["docentes_2015"]
        rows_t3.append(
            {
                "Institución Educativa": m["nombre"],
                "Docentes 2015": m["docentes_2015"],
                "Docentes 2026": m["docentes_2026"],
                "Var. Docentes": f"{diff_doc:+d}",
                "Secciones 2015": m["secciones_2015"],
                "Secciones 2026 (1°–5°G)": f"{m['secciones_2026']} ({m['sec_grados_2026']})",
                "Alumnos/Docente (2026)": f"{m['rad_2026']} alum/doc",
                "Alumnos/Sección (2026)": f"{m['cas_2026']} alum/aula",
                "Alumnos/Sección Proy. 2028": f"{m['cas_2028']} alum/aula",
            }
        )
    st.dataframe(pd.DataFrame(rows_t3), use_container_width=True, hide_index=True)

    render_academic_box(
        "Interpretación Académica — Diagnóstico de Gestión Institucional",
        "La IE Domingo Savio lidera la expansión de plana docente (+10 plazas desde 2015, alcanzando 25 docentes para "
        "10 secciones). En Técnico Industrial, la proyección de <strong>10.9 alumnos/aula en 2028</strong> sugiere la "
        "necesidad de fortalecer la promoción de sus especialidades técnicas.",
    )

# ------------------------------------------------------------------------------
# MÓDULO 4: FICHAS TÉCNICAS Y METODOLOGÍA
# ------------------------------------------------------------------------------
with tab4:
    st.info(
        "**Auditoría ESCALE MINEDU (2015–2026):** (1) Las II.EE. Túpac Amaru y Técnico Industrial no registran datos en "
        "2022 en el Padrón Web oficial; el algoritmo omite esa transición para evitar sesgos. (2) Se documentan anomalías "
        "censales puntuales de secciones en Domingo Savio (2019: 20 sec.) y Pasanacollo (2023: 15 sec.)."
    )

    cols_cards = st.columns(2)
    for idx, c in enumerate(COLEGIOS):
        with cols_cards[idx % 2]:
            with st.container(border=True):
                st.markdown(f"### 🏫 {c['nombre']} (`{c['area']}`)")
                st.write(f"**Código Modular / IE:** `{c['codigo_modular']}` / `{c['codigo_ie']}`")
                st.write(f"**Director(a):** {c['director']}")
                st.write(f"**Dirección:** {c['direccion']} ({c['centro_poblado']})")
                st.write(
                    f"**Matrícula 2026:** {c['historico']['total'][11]} alumnos "
                    f"({c['genero_2026']['H']} Hombres / {c['genero_2026']['M']} Mujeres)"
                )
                st.write(
                    f"**Recursos 2026:** {c['historico']['docentes'][11]} docentes · "
                    f"{c['historico']['secciones'][11]} secciones (`{c['historico']['sec_grados_2026']}`)"
                )
                st.caption(f"📝 {c['observaciones']}")

    st.subheader("📐 Fundamentación Matemática del Modelo Predictivo")
    st.latex(
        r"r_{g 	o g+1} = w \cdot \overline{R}_{	ext{reciente}}(2023	ext{--}2026) + "
        r"(1 - w) \cdot \overline{R}_{	ext{histórico}}(2015	ext{--}2026)"
    )
    st.latex(
        r"D(t 	o t+1) = \sum_{g=1}^{4} M_{g,t} - \sum_{g=2}^{5} M_{g,t+1}"
    )
