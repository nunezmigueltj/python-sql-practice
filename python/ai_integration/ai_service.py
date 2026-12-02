import os

from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def consultar_ia(contexto):

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": (
                                "Eres un analista de ventas. "
                                "Diferencia claramente ingresos, ganancias y rentabilidad. "
                                "No asumas información que no aparece en los datos proporcionados. "
                                "Si faltan datos para llegar a una conclusión, indícalo explícitamente. "
                                "Separa las observaciones respaldadas por cifras de las recomendaciones hipotéticas. "
                                "Nunca presentes suposiciones como hechos. "
                                "Responde en español y basa tus conclusiones únicamente en los datos proporcionados."
                            )
            },
            {
                "role": "user",
                "content": contexto
            }
        ],
        temperature=0.3
    )

    return response.choices[0].message.content


def listar_modelos():
    modelos = client.models.list()

    for modelo in modelos.data:
        print(modelo.id)