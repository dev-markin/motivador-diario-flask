from flask import Flask, jsonify, render_template, request  # NOVO: Importamos 'request'
import random

# 1. Nosso "banco de dados" de frases agora com categorias
FRASES_POR_CATEGORIA = {
    "geral": [
        "O primeiro passo para conseguir algo é acreditar que você pode.",
        "A persistência realiza o impossível.",
        "A jornada de mil milhas começa com um único passo.",
        "Não espere por oportunidades extraordinárias. Agarre ocasiões comuns e as torne grandes.",
        "Você é mais forte do que pensa."
    ],
    "trabalho": [
        "O sucesso é a soma de pequenos esforços repetidos dia após dia.",
        "Foque na jornada, não no destino. A alegria está em fazer.",
        "Grandes coisas vêm para aqueles que não param de acreditar.",
        "Seja a mudança que você deseja ver no mundo dos negócios."
    ],
    "amor": [
        "A vida é melhor quando compartilhada.",
        "O amor é a força mais poderosa do universo.",
        "Amar não é olhar um para o outro, é olhar juntos na mesma direção.",
        "Você é o meu hoje e todos os meus amanhãs."
    ]
}

# 2. Inicializa a aplicação Flask
app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html') 

# 3. Rota da API com lógica de categoria
@app.route('/api/frase', methods=['GET'])
def get_frase():
    # Pega o parâmetro 'categoria' da URL (ex: /api/frase?categoria=amor)
    # Se não houver, assume o valor padrão 'geral'.
    categoria = request.args.get('categoria', 'geral').lower() 
    
    # Verifica se a categoria pedida existe no nosso dicionário
    if categoria not in FRASES_POR_CATEGORIA:
        categoria = "geral" # Se não existir, volta para a categoria geral

    # Escolhe uma frase da lista correspondente à categoria
    frase_escolhida = random.choice(FRASES_POR_CATEGORIA[categoria])
    
    return jsonify({
        "frase": frase_escolhida,
        "categoria": categoria, # Retorna a categoria para podermos testar no Front-end
        "status": "sucesso"
    })

# Rota para o CORS (igual à anterior)
@app.after_request
def add_cors_headers(response):
    response.headers.add('Access-Control-Allow-Origin', '*')
    response.headers.add('Access-Control-Allow-Headers', 'Content-Type,Authorization')
    response.headers.add('Access-Control-Allow-Methods', 'GET,PUT,POST,DELETE')
    return response

# 4. Código para rodar o aplicativo
if __name__ == '__main__':
    app.run(debug=True)