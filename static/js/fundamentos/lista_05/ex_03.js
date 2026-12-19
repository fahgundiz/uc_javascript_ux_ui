//Salvar os campos nas variaveis
const produtInput = document.getElementById("produto");
const precoInput = document.getElementById("preco");
const descontoInput = document.getElementById("desconto");

//Botao calcular e resultado
const btnCalcular = document.getElementById("calcular");
const resultado = document.getElementById("resultado");

//Funcao para calcular desconto
function calcularPreco(preco, desconto_percentual = 10){
    // retornar preco final do produto
    const precoFinal = preco * (1 - desconto_percentual/100);
    return precoFinal;
}


btnCalcular.addEventListener("click", function (){
    //Salvar os valores dos campos
    const produto = produtInput.value.trim();
    const precoString = precoInput.value.trim();
    const descontoString = descontoInput.value.trim();

    //Verificar se todos os campos foram preenchidos
    if (produto == "" || precoString == "" || descontoString == ""){
        resultado.innerHTML = "<p>Erro: Preencha todos os campos</p>";
        return;
    }

    //Converter para number os valores
    const preco = Number(precoString);
    const desconto = Number(descontoString);

    //Adicionar: Verificacao de valores válidos!
    if (preco < 0 || desconto < 0 || desconto > 100) {
        resultado.innerHTML = "<p>Erro: Insira preço e desconto válidos!</p>";
        return;
    }
    
    //aplicar a funcao para determinar preço com desconto
    const precoDesconto = calcularPreco(preco, desconto);

    resultado.innerHTML = "<h1>Resultado desse pedido</h1>"

    resultado.innerHTML += `<p>Nome produto: ${produto} </p>`;
    resultado.innerHTML += `<p>Preço: R$ ${preco} </p>`;
    resultado.innerHTML += `<p>Preço com desconto: R$ ${precoDesconto} </p>`;

})




