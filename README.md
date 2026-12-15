# Clases desbalanceadas: acceso a crédito agrario en Puno

Trabajo del curso **Ciencia de Datos (2026-II)**, FINESI, Universidad Nacional del Altiplano.
Tema: **Clases desbalanceadas**.
Autor: Roberth Carlos Gonzales Mauricio.

**Video de la exposición (YouTube):** https://youtu.be/rBuHoFsC4Uw

## Pregunta

En Puno solo **7.7 %** de los productores agropecuarios solicitó y obtuvo un crédito en los últimos 12 meses: hay unos 12 productores sin crédito por cada uno que lo tiene. ¿Cómo se construye y se evalúa un clasificador cuando la clase que interesa es tan poco frecuente?

## Datos

- **Fuente:** Encuesta Nacional Agropecuaria (ENA) del INEI, rondas 2016, 2017, 2019 y 2022–2025.
- **Extracto:** `datos/credito_puno.csv`, con 11,408 productores del departamento de Puno y 18 variables. El diccionario está en `datos/diccionario.csv`.
- **Respuesta:** `credito` = 1 si el productor solicitó y obtuvo crédito (preguntas P901 y P902). Hay 881 con crédito y 10,527 sin crédito; la razón de desbalance es 11.9.
- `scripts/01_extraer_datos.py` arma el extracto desde la ENA limpia de todo el Perú (`08_limpio.parquet`, publicada en [credito-agro-ena-r](https://github.com/ROBERTHGONZALES/credito-agro-ena-r)).

## Proceso

El análisis está en **`notebooks/clases_desbalanceadas_puno.ipynb`** y sigue las etapas del proceso de ciencia de datos (cada una es un commit):

1. Estructura del proyecto y entorno
2. Obtención de los datos (extracto de la ENA para Puno)
3. Exploración del desbalance y preparación
4. Modelo base: paradoja de la exactitud, matriz de confusión, curvas ROC y PR
5. Validación estratificada y comparación de estrategias
6. Fuga de información al remuestrear antes de validar
7. Umbral según los costos, interpretación y conclusiones
8. Documentación final

## Resultados

Regresión logística con validación cruzada estratificada de 5 pliegues (`resultados/estrategias.csv`):

| Estrategia | Exactitud | Exact. bal. | Precisión | Sensibilidad | F1 | PR-AUC |
|---|---|---|---|---|---|---|
| Trivial (siempre "sin crédito") | 0.923 | 0.500 | 0.000 | 0.000 | 0.000 | 0.077 |
| Regresión logística base | 0.922 | 0.513 | 0.482 | 0.028 | 0.053 | 0.219 |
| Pesos balanceados | 0.707 | 0.697 | 0.165 | 0.686 | 0.266 | 0.220 |
| Submuestreo aleatorio | 0.703 | 0.696 | 0.163 | 0.689 | 0.263 | 0.216 |
| SMOTE | 0.701 | 0.695 | 0.162 | 0.688 | 0.262 | 0.219 |
| Bosque balanceado | 0.724 | 0.710 | 0.175 | 0.694 | 0.280 | 0.226 |
| Umbral ajustado (t ≈ 0.17) | 0.837 | 0.629 | 0.230 | 0.383 | 0.243 | 0.219 |

- **La exactitud engaña:** decir siempre "sin crédito" acierta el 92.3 % de las veces y no detecta a nadie.
- **Las correcciones mueven el punto de corte, no la capacidad de ordenar:** la sensibilidad sube de 3 % a 69 %, pero el PR-AUC se queda en 0.22 (la referencia del azar es 0.077).
- **Fuga de información:** aplicar SMOTE antes de la validación cruzada da un F1 de 0.704; la evaluación correcta da 0.262.
- **Umbral por costos:** si no visitar a un productor que tomaría el crédito cuesta 4 veces más que una visita sin resultado, el umbral óptimo es t* = 1/(1+4) = 0.2, y en los datos el costo mínimo está en 0.22.

![Estrategias](figuras/03_estrategias.png)

## Cómo reproducirlo

Requisitos: Python 3.11 o superior. Se trabajó en **Positron**.

1. Clonar el repositorio:
   ```bash
   git clone https://github.com/roberthgm/desbalance-credito-puno.git
   cd desbalance-credito-puno
   ```
2. Crear el entorno e instalar las librerías:
   ```bash
   python -m venv .venv
   source .venv/bin/activate        # en Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```
3. Abrir la carpeta en Positron, elegir el intérprete de `.venv` y ejecutar `notebooks/clases_desbalanceadas_puno.ipynb` de arriba abajo (**Run All**).
   También se puede ejecutar desde la terminal:
   ```bash
   jupyter nbconvert --to notebook --execute --inplace notebooks/clases_desbalanceadas_puno.ipynb
   ```

El notebook tarda menos de un minuto. Guarda las figuras en `figuras/` y las tablas en `resultados/`. La semilla es 2026.

## Estructura

```
desbalance-credito-puno/
├── datos/
│   ├── credito_puno.csv          extracto de la ENA (Puno)
│   └── diccionario.csv           descripción de las variables
├── scripts/
│   └── 01_extraer_datos.py       arma el extracto desde la ENA limpia
├── notebooks/
│   └── clases_desbalanceadas_puno.ipynb
├── figuras/                      gráficos del notebook
├── resultados/                   tablas del notebook
└── requirements.txt
```

## Referencias

- Chawla, N. V., Bowyer, K. W., Hall, L. O. y Kegelmeyer, W. P. (2002). SMOTE: Synthetic minority over-sampling technique. *Journal of Artificial Intelligence Research*, 16, 321–357.
- Elkan, C. (2001). The foundations of cost-sensitive learning. *IJCAI 2001*, 973–978.
- He, H. y Garcia, E. A. (2009). Learning from imbalanced data. *IEEE TKDE*, 21(9), 1263–1284.
- Lemaître, G., Nogueira, F. y Aridas, C. K. (2017). Imbalanced-learn. *JMLR*, 18(17), 1–5.
- Saito, T. y Rehmsmeier, M. (2015). The precision-recall plot is more informative than the ROC plot when evaluating binary classifiers on imbalanced datasets. *PLoS ONE*, 10(3), e0118432.
- INEI. Encuesta Nacional Agropecuaria (ENA), 2016–2025.
