import requests


# Coordenadas de Santiago de Chile
LATITUD = -33.4489
LONGITUD = -70.6693

# URL de la API de clima (sin registro, gratuita)
API_URL = "https://api.open-meteo.com/v1/forecast"


# Mapa de códigos de clima a descripciones legibles en español
# (open-meteo usa códigos numéricos llamados WMO Weather Codes)
CODIGOS_CLIMA = {
    0: "Despejado",
    1: "Mayormente despejado",
    2: "Parcialmente nublado",
    3: "Nublado",
    45: "Neblina",
    48: "Neblina con escarcha",
    51: "Llovizna leve",
    53: "Llovizna moderada",
    55: "Llovizna intensa",
    61: "Lluvia leve",
    63: "Lluvia moderada",
    65: "Lluvia intensa",
    80: "Chubascos leves",
    81: "Chubascos moderados",
    82: "Chubascos intensos",
    95: "Tormenta eléctrica",
}


def obtener_clima_santiago():
    """
    Consulta la API de open-meteo y retorna el clima actual de Santiago.

    Retorna:
        dict: con claves "temperatura" (float) y "condicion" (str)
        None: si hubo un error de conexión
    """
    try:
        # Parámetros que le pedimos a la API
        params = {
            "latitude": LATITUD,
            "longitude": LONGITUD,
            "current": "temperature_2m,weathercode",
            "timezone": "America/Santiago",
        }

        respuesta = requests.get(API_URL, params=params, timeout=5)
        datos = respuesta.json()

        # Extraemos los valores del nivel "current" de la respuesta
        temperatura = datos["current"]["temperature_2m"]
        codigo = datos["current"]["weathercode"]

        # Buscamos la descripción del código — si no existe, usamos "Desconocido"
        condicion = CODIGOS_CLIMA.get(codigo, "Desconocido")

        return {"temperatura": temperatura, "condicion": condicion}

    except requests.exceptions.ConnectionError:
        print("  ⚠️  Sin conexión para obtener el clima")
        return None

    except Exception as e:
        print(f"  ⚠️  Error al obtener clima: {e}")
        return None
