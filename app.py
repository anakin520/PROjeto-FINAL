import os
import threading
import pyttsx3
from dotenv import load_dotenv
from flask import Flask, render_template, request
from google import genai

load_dotenv()

app = Flask(__name__)
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

INSTRUCAO = (
    "Você é um assistente do site ClimaSaúde. Ajude pessoas a lidar com os efeitos "
    "das mudanças climáticas na saúde, como calor extremo, mudanças bruscas de "
    "temperatura e ar seco ou poluído. Responda em português do Brasil, com linguagem "
    "simples, em no máximo 5 dicas curtas e práticas. Não faça diagnóstico nem indique "
    "remédios. Se os sintomas forem fortes ou durarem muito, recomende procurar um médico."
)

trava_voz = threading.Lock()


def falar(texto):
    with trava_voz:
        voz = pyttsx3.init()
        voz.setProperty("rate", 170)
        voz.say(texto)
        voz.runAndWait()


@app.route("/", methods=["GET", "POST"])
def home():
    resposta = None
    if request.method == "POST":
        problema = request.form["problema"]
        try:
            resultado = client.models.generate_content(
                model="gemini-3.5-flash",
                contents=problema,
                config={"system_instruction": INSTRUCAO},
            )
            resposta = resultado.text
        except Exception as erro:
            print("Erro na IA:", erro)
            resposta = "Desculpe, não consegui gerar as dicas agora. Tente de novo em instantes."
    return render_template("index.html", resposta=resposta)


@app.route("/ouvir", methods=["POST"])
def ouvir():
    texto = request.form.get("texto", "")
    if texto:
        threading.Thread(target=falar, args=(texto,), daemon=True).start()
    return "", 204


if __name__ == "__main__":
    app.run(debug=True)