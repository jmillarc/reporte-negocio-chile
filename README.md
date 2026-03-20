# Reporte de Negocio — Monitor de Indicadores Chile

Herramienta CLI en Python que consulta APIs públicas en tiempo real y genera un reporte
con los principales indicadores económicos de Chile y el clima de Santiago.

## Qué hace

- Obtiene el valor actual del **Dólar, UF y Euro** desde [mindicador.cl](https://mindicador.cl)
- Obtiene el **clima de Santiago** desde [open-meteo.com](https://open-meteo.com)
- Muestra un resumen en consola
- Genera un archivo `reporte.md` con los datos del día

## Ejemplo de output

```
====================================
   REPORTE DE NEGOCIO — HOY
====================================

INDICADORES ECONÓMICOS (Chile)
  Dólar:  $ 920,52
  UF:     $ 39.841,72
  Euro:   $ 1.063,57

CLIMA SANTIAGO
  Temp:   12.9°C
  Estado: Despejado

====================================

Reporte guardado en: reporte.md
```

## Tecnologías

- Python 3
- [`requests`](https://requests.readthedocs.io/) — llamadas HTTP a APIs REST
- APIs públicas: mindicador.cl · open-meteo.com

## Cómo usarlo

**1. Instalar dependencias:**
```bash
pip install requests
```

**2. Ejecutar:**
```bash
python3 reporte_negocio.py
```

## Estructura del proyecto

```
reporte_negocio/
├── reporte_negocio.py   # Script principal y función main()
├── indicadores.py       # Funciones para API mindicador.cl
├── clima.py             # Funciones para API open-meteo.com
└── README.md
```

## Lo que aprendí construyendo esto

- Consumir APIs REST con `requests`
- Organizar código en módulos con responsabilidades separadas
- Manejo de errores de red con `try/except`
- Generar reportes en Markdown desde Python

---

Proyecto de aprendizaje — parte del camino hacia roles en Data/AI.
