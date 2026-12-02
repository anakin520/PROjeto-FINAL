import os
import time
import threading
import pyttsx3
from dotenv import load_dotenv
from flask import Flask, render_template, request
from google import genai

load_dotenv()

app = Flask(__name__)
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

INSTRUCAO = (
    "Você é o assistente do site ClimaSaúde, que ajuda pessoas a cuidarem da saúde "
    "diante das mudanças climáticas, como calor extremo, mudanças bruscas de "
    "temperatura e ar seco ou poluído. "
    "Responda sempre em português do Brasil, com linguagem simples e acolhedora. "
    "Use texto puro, sem asteriscos, sem # e sem markdown. "
    "Siga este formato: primeiro uma frase curta de acolhimento; depois uma linha "
    "'Dicas:' seguida de no máximo 5 dicas, cada uma em uma linha começando com um "
    "traço (-); por fim uma linha 'Quando procurar um médico:' com uma frase curta. "
    "Se a pessoa mencionar idade, criança, idoso, gestante ou doença crônica, adapte "
    "os cuidados. "
    "Não faça diagnóstico e não indique remédios. "
    "Se a mensagem não tiver relação com saúde e clima, diga gentilmente que você "
    "só ajuda com esse assunto."
)

MODELOS = ["gemini-3.5-flash", "gemini-3.5-flash-lite"]

trava_voz = threading.Lock()


def falar(texto):
    with trava_voz:
        voz = pyttsx3.init()
        voz.setProperty("rate", 170)
        voz.say(texto)
        voz.runAndWait()


def gerar_dicas(problema):
    for modelo in MODELOS:
        for tentativa in range(2):
            try:
                resultado = client.models.generate_content(
                    model=modelo,
                    contents=problema,
                    config={"system_instruction": INSTRUCAO},
                )
                return resultado.text
            except Exception as erro:
                print("Erro na IA:", modelo, erro)
                time.sleep(2)
    return None


@app.route("/", methods=["GET", "POST"])
def home():
    resposta = None
    if request.method == "POST":
        problema = request.form["problema"]
        resposta = gerar_dicas(problema)
        if not resposta:
            resposta = "Desculpe, não consegui gerar as dicas agora. Tente de novo em instantes."
    return render_template("index.html", resposta=resposta)


@app.route("/ouvir", methods=["POST"])
def ouvir():
    texto = request.form.get("texto", "")
    if texto:
        threading.Thread(target=falar, args=(texto,), daemon=True).start()
    return "", 204


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)