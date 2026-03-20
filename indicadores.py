import requests


# URL base de la API chilena de indicadores económicos
API_URL = "https://mindicador.cl/api"


def obtener_indicador(nombre):
    """
    Consulta la API de mindicador.cl y retorna el valor actual del indicador.

    Parámetros:
        nombre (str): nombre del indicador — "dolar", "uf", "euro", "ipc"

    Retorna:
        float: el valor actual del indicador
        None: si hubo un error de red o el indicador no existe
    """
    try:
        # Construimos la URL completa: ej. https://mindicador.cl/api/dolar
        url = f"{API_URL}/{nombre}"

        # Hacemos la llamada HTTP GET a la API
        respuesta = requests.get(url, timeout=5)

        # Convertimos la respuesta JSON a un diccionario Python
        datos = respuesta.json()

        # La API retorna una lista de valores — tomamos el más reciente (índice 0)
        valor_actual = datos["serie"][0]["valor"]

        return valor_actual

    except requests.exceptions.ConnectionError:
        print(f"  ⚠️  Sin conexión para obtener '{nombre}'")
        return None

    except Exception as e:
        print(f"  ⚠️  Error al obtener '{nombre}': {e}")
        return None


def formatear_moneda(valor):
    """
    Convierte un número float en string con formato de moneda chilena.

    Ejemplo: 980.5 → "$ 980,50"
    """
    if valor is None:
        return "No disponible"

    # Formateamos con 2 decimales y cambiamos el punto por coma (estilo Chile)
    return f"$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
