# 🇻🇪 ProgresoVenezuela.com

Dashboard informativo para venezolanos y empresas haciendo negocios con Venezuela.

## Secciones

- **OFAC & Sanciones** — Últimas licencias generales emitidas (GL 46–57+)
- **Embajada EE.UU.** — Noticias, visas y alertas de la Embajada en Caracas
- **BCV & Economía** — Tasa de cambio oficial, calculadora USD/Bs., indicadores
- **Asamblea Nacional** — Noticias legislativas con impacto en negocios y transición
- **Búsqueda SDN** — Herramienta para verificar personas/empresas sancionadas

## Ejecutar localmente

```bash
pip install -r requirements.txt
streamlit run Inicio.py
```

## Desplegar en Streamlit Cloud

1. Sube este repo a GitHub (puede ser privado)
2. Ve a share.streamlit.io
3. Conecta el repo, selecciona `Inicio.py`
4. Deploy

## Actualizar tasas BCV

Edita las líneas al inicio de `Inicio.py`:
```python
BCV_USD  = 481.22   # ← actualizar diariamente
BCV_EUR  = 568.52
BCV_DATE = "Lunes 20 Abril 2026"
```

---
© 2026 ProgresoVenezuela.com · info@progresovenezuela.com
