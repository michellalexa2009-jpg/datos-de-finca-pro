# Taller práctico - Artefacto del entorno

## Parte 1: exploración del proyecto

1. ¿Qué carpetas principales tiene el proyecto?

Las carpetas principales son data, src, outputs (la cual contiene internamente reportes, respaldos, dashboard y logs), además de las carpetas de documentación y tareas (docs, taller, ejercicios_estudiante, material_docente, scripts, tests).

2. ¿Cuál archivo se ejecuta para iniciar el programa?

El archivo principal de coordinación es src/main.py.

3. ¿Dónde están los datos de entrada?

Están guardados en la carpeta data/ (específicamente los archivos .csv de producción).

4. ¿Dónde se guardan los reportes?

Se guardan en la ruta estructurada outputs/reportes/.

5. ¿Dónde se guardan los respaldos?

Se guardan en la ruta estructurada outputs/respaldos/.

## Parte 2: ejecución

Ejecuta:

```bash
python src/main.py
```

Responde:

1. ¿Qué mensaje apareció en la terminal?

Apareció el encabezado Proceso finalizado, seguido por las métricas calculadas (Total leche: 162.60 litros, Total maíz: 277.00 kilos), el desglose de alertas generadas, problemas de validación detectados (0) y las rutas absolutas de los archivos generados en outputs/.

2. ¿Cuántas alertas se generaron?

Se generaron exactamente 3 alertas.

3. ¿Qué archivos nuevos aparecieron en `outputs/`?

Aparecieron un reporte en texto plano (reporte_produccion_2026-05-28_21-56-07.txt), un archivo estructurado (resumen_produccion_2026-05-28_21-56-07.json), un archivo de copia de seguridad (respaldo_produccion_semana_2026-05-28_21-56-07.csv) y la interfaz visual (outputs/dashboard/index.html).

4. ¿Qué información muestra el reporte TXT?

Muestra de forma organizada el resumen general de indicadores (totales, promedios de producción y de animales), los días destacados con máximos y mínimos, las tendencias calculadas para cada producto, la lista detallada de alertas operacionales y la bitácora de problemas de validación encontrados.

5. ¿Qué utilidad tiene el dashboard?

Tiene la utilidad de permitir a los administradores o dueños de la finca comprender e interpretar la información del negocio de manera puramente visual e intuitiva a través de barras de rendimiento y métricas destacadas, sin tener que inspeccionar código o archivos de texto plano directamente.

## Parte 3: validación de errores

Ejecuta:

```bash
python src/main.py --data data/produccion_con_errores.csv
```

Responde:

1. ¿Qué errores o advertencias aparecieron?

Aparecieron 5 problemas de validación: (Alta)

Fila 3: Tipo de dato inválido (no se pudo convertir la cadena 'no_disponible' a flotante).

Fila 4: Rango inválido (el maíz no puede tomar valores negativos).

Fila 5: Formato de tiempo inválido (la cadena 'fecha_mala' no coincide con el formato establecido %Y-%m-%d).

Fila 6: Rango inválido (la cantidad de leche supera el rango razonable para la práctica).

Fila 7: Tipo de dato inválido (literal no válido para entero con base 10: 'diecinueve').

2. ¿Por qué esos datos no son confiables?

Porque contienen inconsistencias lógicas (valores negativos en inventarios, producciones biológicamente imposibles o campos de texto donde se requerían mediciones numéricas estrictas), lo cual altera los cálculos y distorsiona la realidad del negocio.

3. ¿Qué pasaría si generamos decisiones con datos incorrectos?

Se tomarían decisiones comerciales erróneas o perjudiciales, como comprar suministros innecesarios, asumir pérdidas falsas, descuidar la salud de los animales por alertas no reales o emitir balances financieros equivocados a los socios de la empresa.

4. ¿Qué hace el programa con las filas válidas?

El programa las separa de forma segura de las filas corruptas, permitiendo que el flujo continúe su curso para procesar, analizar y generar los reportes analíticos únicamente con la información limpia y verificada.

## Parte 4: creación propia

Crea una mejora pequeña. Elige una:

- Cambiar los datos de producción.
- Crear un nuevo CSV de otro contexto.
- Modificar el umbral de alerta.
- Cambiar el texto del reporte.
- Personalizar el dashboard.

Explica qué cambiaste y por qué.

## Parte 5: reflexión

1. ¿Qué tarea repetitiva automatiza este proyecto?

Automatiza la lectura de registros de producción semanales, la inspección de errores de entrada, el cálculo de métricas de rendimiento agropecuario, el almacenamiento de respaldos históricos y la renderización de reportes ejecutivos en múltiples formatos (TXT, JSON, HTML).

2. ¿Qué diferencia hay entre reporte y respaldo?

El reporte es un documento analítico procesado diseñado para la lectura humana y la toma de decisiones (como el TXT o el Dashboard), mientras que el respaldo es una réplica exacta del archivo de datos original (.csv) almacenado de forma segura con marcas de tiempo para evitar pérdidas o destrucción de datos históricos.

3. ¿Por qué es importante validar datos?

Es crucial porque actúa como un escudo de seguridad biológica y comercial para el software; asegura que los análisis e indicadores finales calculados sean verdaderos y consistentes con las reglas operativas reales del entorno.

4. ¿Cómo podrías usar un proyecto similar en tu comunidad?

Se podría adaptar perfectamente para automatizar el control de ventas diarias y stock en una tienda comunitaria, registrar la asistencia y préstamos de libros en una biblioteca de barrio, o controlar el consumo de agua e insumos en un sistema de riego local.

5. ¿Qué aprendiste sobre el uso profesional del entorno de programación?

Aprendí que el desarrollo profesional se basa en la organización modular del código (separando la lectura de datos, las validaciones y los reportes en archivos distintos), en el manejo estricto de parámetros desde la terminal de comandos para flexibilizar la ejecución, y en la importancia de documentar los procesos lógicos y técnicos para asegurar la escalabilidad del sistema.