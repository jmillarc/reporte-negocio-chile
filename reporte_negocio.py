from datetime import datetime

# Importamos las funciones que creamos en nuestros propios módulos
from indicadores import obtener_indicador, formatear_moneda
from clima import obtener_clima_santiago


ARCHIVO_REPORTE = "reporte.md"


def generar_reporte(dolar, uf, euro, clima):
    """
    Construye el texto completo del reporte combinando todos los datos.

    Parámetros:
        dolar, uf, euro (float o None): valores de los indicadores
        clima (dict o None): resultado de obtener_clima_santiago()

    Retorna:
        str: el reporte completo listo para imprimir o guardar
    """
    fecha = datetime.now().strftime("%d/%m/%Y %H:%M")

    # Sección de indicadores económicos
    seccion_indicadores = f"""## Indicadores Económicos (Chile)

| Indicador | Valor |
|-----------|-------|
| Dólar     | {formatear_moneda(dolar)} |
| UF        | {formatear_moneda(uf)} |
| Euro      | {formatear_moneda(euro)} |
"""

    # Sección de clima — si no hay datos, mostramos mensaje alternativo
    if clima:
        seccion_clima = f"""## Clima Santiago

| | |
|-|-|
| Temperatura | {clima['temperatura']}°C |
| Condición   | {clima['condicion']} |
"""
    else:
        seccion_clima = "## Clima Santiago\n\n_No disponible_\n"

    # Armamos el reporte completo
    reporte = f"""# Reporte de Negocio
_Generado el {fecha}_

---

{seccion_indicadores}
---

{seccion_clima}
---

_Fuentes: mindicador.cl · open-meteo.com_
"""
    return reporte


def guardar_reporte(texto, archivo):
    """
    Escribe el texto del reporte en un archivo .md

    Parámetros:
        texto (str): el contenido del reporte
        archivo (str): nombre del archivo donde guardar
    """
    with open(archivo, "w", encoding="utf-8") as f:
        f.write(texto)


def imprimir_resumen(dolar, uf, euro, clima):
    """
    Muestra un resumen compacto en consola (no el reporte completo).
    """
    separador = "=" * 36

    print(f"\n{separador}")
    print("   REPORTE DE NEGOCIO — HOY")
    print(separador)

    print("\nINDICADORES ECONÓMICOS (Chile)")
    print(f"  Dólar:  {formatear_moneda(dolar)}")
    print(f"  UF:     {formatear_moneda(uf)}")
    print(f"  Euro:   {formatear_moneda(euro)}")

    print("\nCLIMA SANTIAGO")
    if clima:
        print(f"  Temp:   {clima['temperatura']}°C")
        print(f"  Estado: {clima['condicion']}")
    else:
        print("  No disponible")

    print(f"\n{separador}\n")


def main():
    """
    Función principal: orquesta la obtención de datos, impresión y guardado.
    Esta función no hace trabajo directo — delega todo a las otras funciones.
    """
    print("Consultando APIs...")

    # Obtenemos todos los datos
    dolar = obtener_indicador("dolar")
    uf = obtener_indicador("uf")
    euro = obtener_indicador("euro")
    clima = obtener_clima_santiago()

    # Mostramos resumen en consola
    imprimir_resumen(dolar, uf, euro, clima)

    # Generamos y guardamos el reporte en Markdown
    texto_reporte = generar_reporte(dolar, uf, euro, clima)
    guardar_reporte(texto_reporte, ARCHIVO_REPORTE)

    print(f"Reporte guardado en: {ARCHIVO_REPORTE}")


# Este bloque asegura que main() solo se ejecute cuando corres el archivo
# directamente — no cuando otro archivo lo importa
if __name__ == "__main__":
    main()
