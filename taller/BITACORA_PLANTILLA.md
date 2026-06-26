# Bitácora técnica - Actividad 3

## 1. Datos generales

- Nombre: Juan Jose Villamil
- Grupo: Mañana
- Fecha: Muy tarde
- Actividad: FINCADATA
- Integrantes, si aplica: David Calderon

## 2. Objetivo de la práctica

Escribe con tus palabras qué buscaba la actividad.

La práctica busca diseñar e implementar un script automatizado en Python para auditar e interpretar datos de rendimiento comercial en entornos reales, asegurando la consistencia de los datos mediante un motor de validación estricta y proporcionando salidas multiplataforma (TXT, JSON, HTML) que faciliten la toma de decisiones gerenciales.

## 3. Comandos ejecutados

Escribe aquí los comandos que usaste:

```bash
python src/diagnostico_entorno.py
python src/main.py

```bash
python src/diagnostico_entorno.py
python src/main.py
python src/main.py --data data/produccion_con_errores.csv
python src/main.py --data data/produccion_reto.csv
```

## 4. Descripción del proceso

Explica paso a paso qué hiciste.

Fase de Inicialización: Se ejecutó el script de diagnóstico para validar la presencia del intérprete de Python, verificar el PATH del entorno y crear de forma dinámica el árbol de directorios de salida.

Fase de Ejecución Base: Se procesó el archivo de producción estándar, analizando la consistencia de sus celdas y confirmando la correcta creación de copias de seguridad temporales e interfaces gráficas locales.

Fase de Depuración de Errores: Se forzó el comportamiento del validador con un set de datos corrupto para verificar el aislamiento selectivo de filas dañadas.

Fase de Personalización Avanzada: Se reestructuró el motor analítico inyectando una regla de control sobre el inventario biológico y se modificaron las propiedades estéticas CSS del dashboard para cumplir con estándares comerciales de producción.

## 5. Evidencias

Incluye capturas de:

1. Proyecto abierto en VS Code.
2. Terminal con el programa ejecutado.
3. Reporte generado.
4. Respaldo generado.
5. Dashboard generado.

Ya estan todas las evidencias en la carpeta EVIDENCIAS


## 6. Errores o advertencias encontradas

Describe qué errores aparecieron y cómo los interpretaste.

Durante la ejecución del archivo con errores (produccion_con_errores.csv), el sistema arrojó 5 advertencias críticas:

Fila 3: Error de tipo (ValueError). La cadena 'no_disponible' no puede convertirse a flotante.

Fila 4: Violación de rango. El peso de maíz es negativo, lo cual es físicamente imposible.

Fila 5: Inconsistencia de formato. La cadena 'fecha_mala' rompe el estándar ISO %Y-%m-%d.

Fila 6: Desbordamiento de tolerancia. El volumen de leche ingresado supera el límite razonable de 200 litros.

Fila 7: Error de tipo. El valor textual 'diecinueve' fue rechazado en una columna de tipo entero.

## 7. Mejora realizada

Explica qué cambiaste o adaptaste en el proyecto.

Reto 2 (Lógica): Se editó analytics.py para añadir una alerta automatizada que se dispara cuando el volumen de animales observados es inferior a 17, protegiendo al negocio contra pérdidas de ganado o fallas en el conteo.

Reto 3 (Visual): Se rediseñó el CSS incrustado en dashboard.py implementando una interfaz ejecutiva en modo oscuro con acentos en morado de alta gama y naranja de atardecer. Se eliminaron los textos planos de plantilla por descripciones operacionales profesionales.

## 8. Conclusión

Responde:

- ¿Qué aprendiste sobre scripts?

Son la base de la automatización industrial; eliminan la ineficiencia del procesamiento manual, garantizando regularidad en las tareas repetitivas de backend.

- ¿Qué aprendiste sobre respaldos?

La duplicación automática e indexada por marcas de tiempo protege los datos históricos de una empresa contra fallos de almacenamiento o manipulaciones accidentales.

- ¿Qué aprendiste sobre reportes?

La generación síncrona en formatos legibles por humanos (TXT/HTML) y por máquinas (JSON) es vital para la interoperabilidad de cualquier sistema empresarial.

- ¿Por qué esta actividad se relaciona con problemas reales?

Este proyecto simula de forma exacta un pipeline ETL (Extracción, Transformación y Carga) corporativo, aplicable a inventarios de tiendas, facturación automatizada o logística de transporte en cualquier sector comercial.

