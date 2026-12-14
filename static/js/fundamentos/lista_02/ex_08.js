//Salvar os campos nas variaveis
const nomeInput = document.getElementById("nome");
const produtInput = document.getElementById("produto");
const precoInput = document.getElementById("preco");
const quantidadeInput = document.getElementById("quantidade");
const descontoInput = document.getElementById("desconto");

//Botao calcular e resultado
const btnCalcular = document.getElementById("calcular");
const resultado = document.getElementById("resultado");

btnCalcular.addEventListener("click", function (){
    //Salvar os valores dos campos
    const nome = nomeInput.value.trim();
    const produto = produtInput.value.trim();
    const precoString = precoInput.value.trim();
    const quantidadeString = quantidadeInput.value.trim();
    const descontoString = descontoInput.value.trim();

    //Verificar se todos os campos foram preenchidos
    if (nome == "" || produto == "" || precoString == "" || quantidadeString == "" || descontoString == ""){
        resultado.innerHTML = "<p>Erro: Preencha todos os campos</p>";
        return;
    }

    //Converter para number os valores
    const preco = Number(precoString);
    const quantidade = Number(quantidadeString);
    const desconto = Number(descontoString);

    //Adicionar: Verificacao de valores válidos!

    // Verificar se o pedido chegou num valor mínimo
    const valor_pedido = preco * quantidade
    const valor_pedido_com_desconto = valor_pedido * (1-desconto/100);
    const valor_minimo = 100
    const condicao = valor_pedido_com_desconto > valor_minimo

    resultado.innerHTML = "<h1>Resultado desse pedido</h1>"
    const valorPassou = condicao ? resultado.innerHTML += "<p>Pedido atingiu o valor mínimo de R$ 100</p>": resultado.innerHTML += "<p>Pedido não atingiu o valor mínimo de R$ 100</p>"

    resultado.innerHTML += `<p>Nome cliente: ${nome} </p>`;
    resultado.innerHTML += `<p>Nome produto: ${produto} </p>`;
    resultado.innerHTML += `<p>Preço item: R$ ${preco} </p>`;
    resultado.innerHTML += `<p>Quantidade: ${quantidade} </p>`;
    resultado.innerHTML += `<p>Desconto percentual: ${desconto}% </p>`;
    resultado.innerHTML += `<p>Valor sem desconto: R$ ${valor_pedido} </p>`;
    resultado.innerHTML += `<p>Valor com desconto: R$ ${valor_pedido_com_desconto} </p>`;




})




