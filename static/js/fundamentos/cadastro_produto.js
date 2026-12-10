// Salvar os valores do HTML no javascript
let nome_input = document.getElementById("nome_produto");
let preco_input = document.getElementById("preco_produto");
let quantidade_produto = document.getElementById("quantidade_produto");

let resultado = document.getElementById("resultado");

let btn_cadastrar = document.getElementById("cadastrar");

btn_cadastrar.addEventListener("click", function() {
    let preco_total = preco_input.value * quantidade_produto.value;
    resultado.textContent += `Resultado: R$ ${preco_total} `
});
