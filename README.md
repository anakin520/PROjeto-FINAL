<div align="center">

# 🌡️ ClimaSaúde

### Cuide da sua saúde num clima que está mudando

Um site com **inteligência artificial** que recebe o que você está sentindo e devolve **dicas práticas** para lidar com os efeitos das mudanças climáticas na saúde, e ainda **lê a resposta em voz alta**.
### 🌐 [Acesse o site ao vivo](https://climasaude.onrender.com)

*Na primeira abertura, o site pode levar cerca de 1 minuto para acordar. É só esperar.*
![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-servidor-000000?style=for-the-badge&logo=flask&logoColor=white)
![Gemini](https://img.shields.io/badge/Gemini-IA-4285F4?style=for-the-badge&logo=googlegemini&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)

</div>

---

## 💡 Sobre o projeto

Calor extremo, mudanças bruscas de temperatura e ar seco ou poluído deixam o corpo mais sujeito a **gripes e problemas respiratórios**. O **ClimaSaúde** ajuda a pessoa a se cuidar: ela escreve o que está sentindo e a IA responde com cuidados práticos, em linguagem simples.

> 💬 *"Meu avô de 70 anos está passando mal com o calor."*
>
> 🤖 A IA responde com uma frase de acolhimento, até 5 dicas curtas adaptadas ao caso e um aviso de quando procurar um médico.

<!-- Quando tiver um print do site, salve em docs/tela.png e apague esta linha e a de baixo:
![Tela do ClimaSaúde](docs/tela.png)
-->

---

## ✨ Funcionalidades

- 🤖 **Dicas feitas por IA** (Gemini), adaptadas à idade e à situação da pessoa
- 🔊 **Voz**: o botão "Ouvir a resposta" lê as dicas em voz alta
- 💡 **Dicas rápidas** sobre calor, mudança de temperatura, ar seco e cuidados do dia a dia
- 📱 **Funciona no computador e no celular**

---

## 🛠️ Tecnologias

**Python** · **Flask** · **API do Gemini** · **pyttsx3** · **HTML** · **CSS**

---

## 🚀 Como rodar

**1. Baixe o projeto**

```bash
git clone https://github.com/anakin520/PROjeto-FINAL.git
cd PROjeto-FINAL
```

**2. Instale as bibliotecas**

```bash
pip install flask google-genai python-dotenv pyttsx3
```

**3. Crie sua chave gratuita do Gemini**

Em [aistudio.google.com/apikey](https://aistudio.google.com/apikey).

**4. Crie o arquivo `.env`** na pasta do projeto, com uma linha só, sem espaços e sem aspas:

```
GEMINI_API_KEY=cole_sua_chave_aqui
```

> 🔒 Nunca compartilhe sua chave. O arquivo `.env` não vai para o GitHub.

**5. Rode o site**

```bash
python app.py
```

Abra **http://127.0.0.1:5000** no navegador. 🎉

> 🔊 A voz sai pelas caixas de som do computador onde o site está rodando.

---

## ⚠️ Aviso importante

As dicas geradas pela IA são **informativas** e **não substituem uma consulta médica**. Se os sintomas forem fortes ou durarem muito tempo, procure atendimento de saúde.

---

<div align="center">

**🌱 Pequenas ações, grande impacto.**

</div>
