# Bitácora de acciones - Semana 15

Nombre(s): Sara Nikol Salgado Villada  
Fecha: Semana 15  
Entorno utilizado: Visual Studio Code y Python

| Nº | Acción realizada | Comando usado | Resultado obtenido | Error encontrado | Ajuste aplicado | Evidencia |
|---:|---|---|---|---|---|---|
| 1 | Abrir proyecto en VS Code | No aplica | El proyecto se abrió correctamente y se identificaron carpetas principales. | Ninguno | Se revisó la estructura antes de ejecutar. | Captura 1 |
| 2 | Verificar Python | `python --version` | Se mostró la versión de Python instalada. | Ninguno | Se confirmó que el entorno podía ejecutar Python. | Captura 2 |
| 3 | Instalar dependencias | `pip install -r requirements.txt` | Se instalaron o verificaron pandas y matplotlib. | Ninguno | Se revisó que las librerías estuvieran disponibles. | Captura 3 |
| 4 | Explorar datos | `python src/01_explorar_datos.py` | Se identificaron 1680 registros y las columnas reales del CSV. | Ninguno | Se usaron los nombres reales de columnas para corregir scripts. | Captura 4 |
| 5 | Generar resultados | `python src/02_generar_resultados.py` | Se generó reporte y resumen CSV. | Ruta y columnas incorrectas en el script base. | Se corrigió el nombre del archivo y las columnas `litros_leche`, `kilos_maiz` y `finca`. | Captura 5 |
| 6 | Generar gráfico | `python src/03_generar_grafico.py` | Se generó el gráfico de barras de producción de leche. | Nombre incorrecto del resumen CSV y columna de ordenamiento inexistente. | Se corrigió a `resumen_fincas.csv` y se ordenó por `litros_leche`. | Captura 6 |
| 7 | Validar trabajo | `python src/04_validar_trabajo.py` | El laboratorio quedó completado correctamente. | Ninguno | Se verificó que existieran reporte, resumen y gráfico. | Captura 7 |

## Reflexión técnica breve

Aprendí que la depuración debe hacerse con calma y siguiendo el mensaje de error, no cambiando código al azar. En este reto fue importante revisar primero los nombres reales de columnas del CSV, porque los errores principales venían de rutas y columnas incorrectas. También comprendí que en un trabajo colaborativo no solo importa programar, sino organizar roles, probar resultados, documentar decisiones y comunicar lo obtenido con recursos visuales. El gráfico de barras fue útil porque permite comparar rápidamente la producción de leche por finca y explicar los resultados de forma más clara.
