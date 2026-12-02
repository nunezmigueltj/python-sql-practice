def analizar_ventas(ventas):
    pokemon = {}
    ingresos_totales = 0
    unidades_totales = 0

    for v in ventas:
        if v["pokemon"] in pokemon:
            pokemon[v["pokemon"]]["ingresos"] += v["precio"] * v["cantidad"]
            pokemon[v["pokemon"]]["ventas"] += v["cantidad"]
        else:
            pokemon[v["pokemon"]] = {
                "ingresos": v["precio"] * v["cantidad"],
                "ventas": v["cantidad"]
            }

        ingresos_totales += v["precio"] * v["cantidad"]
        unidades_totales += v["cantidad"]


    for nombre, datos in pokemon.items():
        datos["porcentaje"] = datos["ingresos"] / ingresos_totales * 100
        datos["precio_promedio"] = datos["ingresos"] / datos["ventas"]
        

    return {
            "productos": sorted(
                        pokemon.items(),
                        key=lambda elemento: elemento[1]["ingresos"],
                        reverse=True
                        ),
            "ingresos_totales": ingresos_totales,
            "unidades_totales": unidades_totales
    }


def preparar_contexto(resultados):
    respuesta = "Reporte de ventas:\n\n"

    for posicion, (pokemon, datos) in enumerate(resultados["productos"], start=1):
        respuesta += (
            f"{posicion}. {pokemon}: "
            f"${datos['ingresos']} "
            f"({datos['ventas']} unidades)\n"
            f"({datos['porcentaje']:.2f}% del total)\n"
            f"Precio promedio: ${datos['precio_promedio']:.2f}\n"
        )

    respuesta += (
        f"Ingresos totales: ${resultados['ingresos_totales']}\n"
        f"Unidades totales: {resultados['unidades_totales']}"
    )
    
    return respuesta