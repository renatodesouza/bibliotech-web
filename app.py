from flask import Flask, render_template
import requests


app = Flask(__name__)

API_BASE_URL = "http://127.0.0.1:8000/bibli/api"


@app.route('/')
def listar_livros():
    # Fazendo a requisição GET para o endpoint de livros do Bibliotech
    try:
        resposta = requests.get(f"{API_BASE_URL}/livros/")
        resposta.raise_for_status() # Dispara um erro se o status http nao for 2xx
        dados_api = resposta.json()
        
        # O ajuste da paginação que conversamos antes, super importante no DRF!
        livros = dados_api.get('results', dados_api) if isinstance(dados_api, dict) else dados_api
    except requests.exceptions.RequestException as e:
        print(f"Erro ao conectar com a API: {e}")
        livros = [] # Se a API estiver offline retornamos uma lista vazia

    return render_template('livros.html', livros=livros)

if __name__ == '__main__':
    # Rodando o flask na porta 5000 para nao dar conflito com a porta 8000
    app.run(debug=True, port=5000)
        