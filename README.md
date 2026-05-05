# Bibliotech Web 📚

Este é o projeto front-end (consumidor) do ecossistema **Bibliotech**. Desenvolvido em **Flask**, ele atua como uma interface web que consome os dados fornecidos pela API RESTful do Bibliotech (desenvolvida em Django REST Framework).

O objetivo principal desta aplicação é demonstrar a comunicação Server-to-Server, separação de responsabilidades (Backend/Frontend) e a renderização dinâmica de dados utilizando o motor de templates Jinja2.

## 🚀 Funcionalidades Atuais

- Consumo do endpoint público de acervo de livros da API Bibliotech.
- Tratamento nativo para paginação de resultados do Django REST Framework.
- Renderização dinâmica de HTML via Jinja2.
- Tratamento de exceções para falhas de conexão com a API (garantindo que a aplicação não quebre caso o backend esteja offline).

## 🛠️ Tecnologias Utilizadas

- **Python 3**
- **Flask** (Framework Web)
- **Requests** (Biblioteca para requisições HTTP)
- **HTML5 & CSS3** (Estilização embutida para prototipação rápida)
- **Jinja2** (Motor de Templates)

## ⚙️ Pré-requisitos

Antes de iniciar, certifique-se de ter o [Python](https://www.python.org/) instalado em sua máquina. 
Além disso, para que os dados sejam exibidos, é necessário que o **Backend do Bibliotech** esteja em execução (seja localmente ou via Docker) e acessível através da porta `8000`.

## 📦 Como rodar o projeto localmente

Siga o passo a passo abaixo para rodar a aplicação na sua máquina:

1. **Clone o repositório:**
   ```bash
   git clone [https://github.com/renatodesouza/bibliotech-web.git](https://github.com/renatodesouza/bibliotech-web.git)
   cd bibliotech-web

2. Crie e ative um ambiente virtual (Recomendado):

No Linux/macOS:

Bash
python -m venv venv
source venv/bin/activate
No Windows:

Bash
python -m venv venv
venv\Scripts\activate

3. Instale as dependências:
(Nota: Caso ainda não tenha gerado um requirements.txt, você pode rodar pip install Flask requests)

Bash
pip install -r requirements.txt

4. Configuração da API:
Certifique-se de que a variável API_BASE_URL dentro de app.py aponta para o endereço correto do seu backend em execução (Padrão: http://127.0.0.1:8000/bibli/api).

5. Execute a aplicação Flask:

Bash
python app.py

6. Acesse no navegador:
Abra http://127.0.0.1:5000 no seu navegador para ver o acervo sendo consumido em tempo real.

👨‍💻 Autor
Renato de Souza Lucas Gonçalves

https://www.linkedin.com/in/renato-de-souza-lucas/

https://github.com/renatodesouza

Este projeto faz parte de um ecossistema de estudos focado no aprimoramento de habilidades em desenvolvimento Backend e integrações de sistemas.
