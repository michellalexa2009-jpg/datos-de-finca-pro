from __future__ import annotations

from datetime import datetime
from pathlib import Path

from fincadata.models import AnalisisProduccion, ProblemaValidacion, RegistroProduccion


def generar_dashboard_html(
    analisis: AnalisisProduccion,
    registros: list[RegistroProduccion],
    problemas: list[ProblemaValidacion],
    carpeta_dashboard: Path,
) -> Path:
    """Genera un dashboard HTML autocontenido para visualizar resultados."""
    ruta = carpeta_dashboard / "index.html"
    barras_leche = construir_barras(registros, "leche_litros", max(r.leche_litros for r in registros))
    barras_maiz = construir_barras(registros, "maiz_kilos", max(r.maiz_kilos for r in registros))
    alertas_html = construir_lista(analisis.alertas, "No se encontraron alertas.")
    problemas_html = construir_lista(
        [f"Fila {p.fila}: {p.mensaje}" for p in problemas],
        "No se detectaron problemas de validación.",
    )

    html = f"""<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>FincaData Pro - Centro de Analítica Comercial</title>
  <style>
    :root {{
      --bg: #070a12;
      --card: #111625;
      --card-soft: #1e2538;
      --text: #f3f4f6;
      --muted: #9ca3af;
      --accent: #8b5cf6; /* Morado deportivo premium */
      --accent-2: #f97316; /* Naranja de atardecer vibrante */
      --warning: #f59e0b;
      --danger: #ef4444;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      font-family: Arial, Helvetica, sans-serif;
      background: radial-gradient(circle at top left, #1e1b4b 0, var(--bg) 40%, #030712 100%);
      color: var(--text);
    }}
    header {{
      padding: 40px 24px 24px;
      max-width: 1180px;
      margin: auto;
    }}
    .eyebrow {{ color: var(--accent-2); text-transform: uppercase; letter-spacing: 2px; font-size: 13px; font-weight: bold; }}
    h1 {{ margin: 10px 0; font-size: clamp(32px, 5vw, 56px); line-height: 1; letter-spacing: -1px; }}
    .subtitle {{ color: var(--muted); font-size: 18px; max-width: 780px; margin-bottom: 20px; }}
    main {{ max-width: 1180px; margin: auto; padding: 24px; }}
    .grid {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; }}
    .card {{ background: rgba(17, 22, 37, 0.9); border: 1px solid rgba(255,255,255,0.06); border-radius: 16px; padding: 24px; box-shadow: 0 20px 40px rgba(0,0,0,0.3); }}
    .metric {{ font-size: 32px; font-weight: bold; margin: 8px 0; color: var(--text); }}
    .label {{ color: var(--muted); font-size: 12px; text-transform: uppercase; letter-spacing: 1.5px; font-weight: 600; }}
    .section {{ margin-top: 24px; }}
    .two {{ display: grid; grid-template-columns: 1fr 1fr; gap: 20px; }}
    .bar-row {{ display: grid; grid-template-columns: 95px 1fr 75px; gap: 12px; align-items: center; margin: 14px 0; }}
    .bar-bg {{ background: var(--card-soft); border-radius: 999px; height: 16px; overflow: hidden; }}
    .bar {{ height: 100%; border-radius: 999px; background: linear-gradient(90deg, var(--accent), var(--accent-2)); }}
    ul {{ padding-left: 20px; color: var(--text); }}
    li {{ margin: 10px 0; line-height: 1.4; }}
    .pill {{ display:inline-block; padding: 6px 14px; border-radius: 999px; background: rgba(139, 92, 246, 0.15); color: #a78bfa; font-size: 13px; font-weight: 600; border: 1px solid rgba(139, 92, 246, 0.2); }}
    h2 {{ font-size: 22px; margin-top: 0; color: var(--text); border-bottom: 1px solid rgba(255,255,255,0.05); padding-bottom: 10px; }}
    footer {{ color: var(--muted); text-align: center; padding: 40px 20px; border-top: 1px solid rgba(255,255,255,0.05); margin-top: 40px; font-size: 14px; }}
    @media (max-width: 900px) {{ .grid, .two {{ grid-template-columns: 1fr; }} }}
  </style>
</head>
<body>
  <header>
    <div class="eyebrow">Consola de Control Comercial Activa</div>
    <h1>FincaData Pro - Monitoreo Operacional</h1>
    <p class="subtitle">Procesamiento y auditoría en tiempo real de flujos agropecuarios e inventario biológico.</p>
    <span class="pill">Última actualización: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</span>
  </header>

  <main>
    <section class="grid">
      <div class="card"><div class="label">Total Leche Producida</div><div class="metric">{analisis.total_leche:.1f} L</div></div>
      <div class="card"><div class="label">Rendimiento Promedio Leche</div><div class="metric">{analisis.promedio_leche:.1f} L</div></div>
      <div class="card"><div class="label">Total Maíz Cosechado</div><div class="metric">{analisis.total_maiz:.1f} kg</div></div>
      <div class="card"><div class="label">Rendimiento Promedio Maíz</div><div class="metric">{analisis.promedio_maiz:.1f} kg</div></div>
    </section>

    <section class="two section">
      <div class="card">
        <h2>Distribución Diaria - Leche (L)</h2>
        {barras_leche}
      </div>
      <div class="card">
        <h2>Distribución Diaria - Maíz (kg)</h2>
        {barras_maiz}
      </div>
    </section>

    <section class="two section">
      <div class="card">
        <h2>Métricas e Indicadores Técnicos</h2>
        <p><strong>Dinámica de Leche:</strong> {analisis.tendencia_leche}</p>
        <p><strong>Dinámica de Maíz:</strong> {analisis.tendencia_maiz}</p>
        <p><strong>Pico Máximo Leche:</strong> {analisis.max_leche_dia} ({analisis.max_leche_valor:.1f} L)</p>
        <p><strong>Mínimo Registrado Leche:</strong> {analisis.min_leche_dia} ({analisis.min_leche_valor:.1f} L)</p>
      </div>
      <div class="card">
        <h2>Alertas de Control de Operaciones</h2>
        {alertas_html}
      </div>
    </section>

    <section class="section card">
      <h2>Registro de Errores e Inconsistencias de Validación</h2>
      {problemas_html}
    </section>
  </main>
  <footer>FincaData Pro - Plataforma Comercial Autorregulada - 2026</footer>
</body>
</html>"""

    ruta.write_text(html, encoding="utf-8")
    return ruta


def construir_barras(registros: list[RegistroProduccion], campo: str, maximo: float) -> str:
    """Construye barras HTML proporcionales al valor máximo."""
    partes: list[str] = []
    for registro in registros:
        valor = getattr(registro, campo)
        porcentaje = 0 if maximo == 0 else (valor / maximo) * 100
        unidad = "L" if campo == "leche_litros" else "kg"
        partes.append(
            f'<div class="bar-row"><span>{registro.dia.capitalize()}</span>'
            f'<div class="bar-bg"><div class="bar" style="width:{porcentaje:.1f}%"></div></div>'
            f'<span>{valor:.1f} {unidad}</span></div>'
        )
    return "\n".join(partes)


def construir_lista(items: list[str], mensaje_vacio: str) -> str:
    """Convierte una lista de textos en una lista HTML."""
    if not items:
        return f"<p style='color: var(--muted); font-style: italic;'>{mensaje_vacio}</p>"
    return "<ul>" + "".join(f"<li>{item}</li>" for item in items) + "</ul>"