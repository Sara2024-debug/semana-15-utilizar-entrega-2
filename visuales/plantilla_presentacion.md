# Plantilla de presentación de resultados

## 1. Título del reto

**Reto colaborativo: comunicación visual de producción rural**

Nombre del equipo: Equipo Semana 15  
Integrantes: Sara Nikol Salgado Villada  
Roles: Coordinadora, programadora, tester, documentadora, diseñadora visual y vocera.

## 2. Problema identificado

Varias fincas rurales registraron datos de producción de leche y maíz. El problema era que esos datos estaban en un archivo CSV y necesitaban ser organizados para identificar resultados importantes, como la finca con mayor producción y los registros que requerían revisión.

## 3. Datos utilizados

Se utilizó el archivo:

```text
data/produccion_fincas.csv
```

El archivo contiene **1680 registros** y columnas como fecha, semana, finca, zona, responsable del equipo, litros de leche, kilos de maíz, calidad del dato y observación.

## 4. Proceso realizado

1. Abrimos el proyecto en VS Code.
2. Verificamos Python y las dependencias.
3. Exploramos los datos del CSV.
4. Corregimos errores de rutas y nombres de columnas.
5. Generamos un reporte en texto.
6. Generamos un gráfico de barras.
7. Validamos que los archivos esperados existieran.
8. Preparamos conclusiones para comunicar los resultados.

## 5. Resultado principal

El total de leche registrado fue de **84635.84 litros** y el total de maíz fue de **276469.90 kilos**.

La finca con mayor producción de leche fue **Buena Vista**, con **11763.69 litros**.

La finca con mayor cosecha de maíz fue **San Miguel**, con **35408.91 kilos**.

También se identificaron **127 registros** que requieren revisión.

## 6. Recurso visual utilizado

Se utilizó un **gráfico de barras** para mostrar la producción total de leche por finca. Este recurso visual ayuda porque permite comparar cantidades de forma rápida y clara.

Archivo generado:

```text
resultados/grafico_produccion_leche.png
```

## 7. Errores y mejoras

- Error 1: El script de resultados usaba un nombre de archivo incorrecto. Se corrigió para leer `produccion_fincas.csv`.
- Error 2: El script usaba columnas que no existían. Se corrigieron por `litros_leche`, `kilos_maiz` y `finca`.
- Error 3: El script de gráfico buscaba `resumen_finca.csv`, pero el archivo correcto era `resumen_fincas.csv`.
- Mejora: Se agregó un reporte más completo con totales, resultados destacados y conclusión técnica.

## 8. Conclusión

El equipo aprendió que un reto colaborativo requiere organización, pruebas, documentación y comunicación clara. No basta con generar resultados; también es necesario explicarlos con evidencias y recursos visuales. El gráfico permitió comunicar mejor la información y el reporte dejó una evidencia técnica del análisis realizado.
