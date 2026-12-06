# Observatorio Predictivo ESCALE Nuñoa (2015–2028) — Edición Python + Plotly (Stlite)

Sistema analítico y predictivo desarrollado **100 % en Python (`Streamlit`, `Pandas`, `NumPy`, `Plotly`)** que se ejecuta directamente en el navegador mediante **Stlite (WebAssembly)** sin requerir servidor backend ni base de datos externa.

## Archivos del Repositorio
* `index.html`: Cargador oficial de Stlite (`@stlite/mountable`) que monta la aplicación Python en el navegador.
* `app.py`: Lógica estadística, modelo de flujo de cohortes, gráficos interactivos Plotly, tablas e interpretaciones académicas.
* `data_escale.py`: Base de datos verificada ESCALE MINEDU (2015–2026) de los 4 colegios secundarios de Nuñoa.

## Despliegue en GitHub Pages
1. Crea un repositorio público en GitHub (por ejemplo, `observatorio-escale-nunoa-python`).
2. Sube los archivos `index.html`, `app.py`, `data_escale.py` y `README.md` a la raíz (`main`).
3. Ve a **Settings → Pages**, selecciona **Deploy from a branch**, elige `main` y `/ (root)`, y haz clic en **Save**.
