


import os
from groq import Groq

with open(".env") as f:
    for line in f:
        if line.startswith("GROQ_API_KEY"):
            os.environ["GROQ_API_KEY"] = line.strip().split("=", 1)[1]

client = Groq(api_key=os.environ["GROQ_API_KEY"])

def analisar_codigo(codigo):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": "Voce e um desenvolvedor Python senior especialista em code review. Analise o codigo fornecido e retorne: 1. Pontos positivos 2. Possiveis problemas ou bugs 3. Sugestoes de melhoria 4. Nota geral de qualidade (0-10). Seja direto e objetivo."
            },
            {
                "role": "user",
                "content": "Analise este codigo Python:\n\n" + codigo
            }
        ]
    )
    return response.choices[0].message.content


if __name__ == "__main__":
    codigo_teste = """
def calcular_media(numeros):
    total = 0
    for n in numeros:
        total = total + n
    media = total / len(numeros)
    return media

resultado = calcular_media([10, 20, 30])
print(resultado)
"""
    print("Analisando codigo...\n")
    analise = analisar_codigo(codigo_teste)
    print(analise)