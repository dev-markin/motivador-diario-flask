document.addEventListener('DOMContentLoaded', function() {
    
    // 1. Encontra TODOS os botões de categoria
    const categoryButtons = document.querySelectorAll('.category-btn');
    const fraseDisplay = document.getElementById('frase-display');
    
    // Função principal que busca e exibe a frase
    function buscarFrase(categoria) {
        // Altera o texto para dar feedback ao usuário
        fraseDisplay.textContent = `Buscando frase de ${categoria}...`; 
        
        // 2. Faz a requisição, usando o parâmetro na URL
        fetch(`http://127.0.0.1:5000/api/frase?categoria=${categoria}`)
            .then(response => response.json())
            .then(data => {
                if (data.status === 'sucesso') {
                    // 3. Exibe a frase
                    fraseDisplay.textContent = data.frase;
                } else {
                    fraseDisplay.textContent = "Erro ao buscar frase. Tente novamente!";
                }
            })
            .catch(error => {
                fraseDisplay.textContent = "Erro de conexão. O servidor está rodando?";
                console.error('Erro de Fetch:', error);
            });
    }

    // 4. Adiciona um "listener" (ouvinte) para CADA botão
    categoryButtons.forEach(button => {
        button.addEventListener('click', function() {
            // Pega o valor do atributo 'data-categoria' do botão clicado
            const categoriaSelecionada = this.getAttribute('data-categoria'); 
            
            // Chama a função de busca
            buscarFrase(categoriaSelecionada);
        });
    });

    // 5. Chamada inicial para mostrar uma frase padrão quando a página carregar
    buscarFrase('geral');
});