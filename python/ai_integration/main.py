from sales_service import analizar_ventas, preparar_contexto
from ai_service import consultar_ia


ventas = [
    {"pokemon": "Charizard", "precio": 1500, "cantidad": 2},
    {"pokemon": "Pikachu", "precio": 500, "cantidad": 4},
    {"pokemon": "Gengar", "precio": 800, "cantidad": 3},
    {"pokemon": "Charizard", "precio": 2000, "cantidad": 1},
]

# print(preparar_contexto(analizar_ventas([])))

resultados = analizar_ventas(ventas)

contexto = preparar_contexto(resultados)


try:
    respuesta = consultar_ia(contexto)
    print(respuesta)

except Exception as error:
    print(f"Error al consultar la IA: {error}")
