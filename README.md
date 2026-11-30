<div align="center">

# 🌡️ ClimaSaúde

### Cuide da sua saúde num clima que está mudando

Um site com **inteligência artificial** que recebe o que você está sentindo e devolve **dicas práticas** para lidar com os efeitos das mudanças climáticas na saúde.

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-servidor-000000?style=for-the-badge&logo=flask&logoColor=white)
![Gemini](https://img.shields.io/badge/Gemini-IA-4285F4?style=for-the-badge&logo=googlegemini&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)

</div>

---

## 💡 Sobre o projeto

Calor extremo, mudanças bruscas de temperatura e ar seco ou poluído deixam o corpo mais sujeito a **gripes e problemas respiratórios**. Muita gente quer se cuidar, mas não sabe por onde começar.

O **ClimaSaúde** resolve isso de um jeito simples: a pessoa escreve o que está sentindo e a IA responde com cuidados práticos, em linguagem fácil de entender.

> 💬 *"Peguei gripe depois de uma semana de calor e noites frias."*
>
> 🤖 A IA responde com até 5 dicas curtas, como hidratação, descanso e cuidados com a temperatura, e avisa quando é hora de procurar um médico.

<!-- Quando tiver um print do site, salve em docs/tela.png e apague esta linha e a de baixo:
![Tela do ClimaSaúde](docs/tela.png)
-->

---

## ⚙️ Como funciona

```
 Pessoa escreve o problema
            │
            ▼
   Formulário (HTML + CSS)
            │
            ▼
     Servidor em Flask
            │
            ▼
      API do Gemini (IA)
            │
            ▼
  Dicas aparecem na página
```

1. A pessoa descreve o que está sentindo no formulário.
2. O **Flask** recebe o texto e envia para a **API do Gemini**.
3. A IA, com instruções específicas, responde em português, sem fazer diagnóstico.
4. A resposta aparece na página, que desce sozinha até ela.

---

## 🛠️ Tecnologias

| Tecnologia | Para que usamos |
|---|---|
| **HTML** | Estrutura das páginas |
| **CSS** | Visual, cores e adaptação para celular |
| **Flask** | Servidor que liga o site à IA |
| **API do Gemini** | Gera as dicas de saúde |
| **python-dotenv** | Guarda a chave da API em segurança |

---

## 📁 Estrutura do projeto

```
PROjeto-FINAL/
├── app.py              # Servidor Flask e conexão com a IA
├── templates/
│   └── index.html      # Página do site
├── static/
│   └── style.css       # Estilo da página
├── .gitignore          # Arquivos que não vão para o GitHub
└── README.md           # Este arquivo
```

---

## 🚀 Como rodar no seu computador

**1. Baixe o projeto**

```bash
git clone https://github.com/anakin520/PROjeto-FINAL.git
cd PROjeto-FINAL
```

**2. Instale as bibliotecas**

```bash
pip install flask google-genai python-dotenv
```

**3. Pegue uma chave gratuita do Gemini**

Crie sua chave em [aistudio.google.com/apikey](https://aistudio.google.com/apikey).

**4. Crie o arquivo `.env`**

Na pasta do projeto, crie um arquivo chamado `.env` com uma linha só, sem espaços e sem aspas:

```
GEMINI_API_KEY=cole_sua_chave_aqui
```

> 🔒 O arquivo `.env` **não vai para o GitHub** (está no `.gitignore`). Nunca compartilhe sua chave.

**5. Rode o site**

```bash
python app.py
```

Abra o navegador em **http://127.0.0.1:5000** e teste. 🎉

---

## 🗺️ Próximos passos

- [x] Estrutura do site com HTML e CSS
- [x] Servidor com Flask
- [x] IA do Gemini gerando as dicas
- [x] Chave da API protegida com `.env`
- [ ] Síntese de voz com **pyttsx3** (botão "Ouvir a resposta")
- [ ] Indicador de "Carregando..." enquanto a IA responde
- [ ] Seção com dicas rápidas (ex.: como se proteger do calor)
- [ ] Reconhecimento de imagens com **Teachable Machine** e **YOLOv3**
- [ ] **Bot do Discord** com dicas de saúde para a comunidade
- [ ] Hospedar o site na internet

---

## ⚠️ Aviso importante

As dicas geradas pela IA são **informativas** e **não substituem uma consulta médica**. Se os sintomas forem fortes ou durarem muito tempo, procure atendimento de saúde.

---

## 👥 Equipe

Projeto desenvolvido como trabalho do curso.

| Nome | Responsabilidade |
|---|---|
| Kinkin | Desenvolvimento do site |
| *(nome)* | *(parte do projeto)* |
| *(nome)* | *(parte do projeto)* |
| *(nome)* | *(parte do projeto)* |

---

<div align="center">

**🌱 Pequenas ações, grande impacto.**

Feito com 💙 para ajudar as pessoas a se cuidarem num mundo que está mudando.

</div>
