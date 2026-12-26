//Salvar os campos nas variaveis
const nomeInput = document.getElementById("nome");
const precoInput = document.getElementById("preco");
const quantidadeInput = document.getElementById("quantidade");

//Botao calcular e resultado
const btnCalcular = document.getElementById("calcular");
const resultado = document.getElementById("resultado");

//criar o array de objetos
const produtos = [];

//funcao calcular valor do estoque
function calcularValorEstoque(produtos){
    let soma = 0;
    for (const produto of produtos) {
        soma += produto.preco * produto.quantidade;
    }
    return soma;
}


//funcao para listar os produtos
function listarProdutos(){

    //chamar funcao para calcular valor total em estoque
    const valorTotalEstoque = calcularValorEstoque(produtos);

    //limpar a tela
    resultado.innerHTML = "";

    resultado.innerHTML += `<h1>Produtos:</h1>`;  
    resultado.innerHTML += `<h1>Valor total: ${valorTotalEstoque} </h1>`;  

    for (const produto of produtos) {

        resultado.innerHTML += `<p>Produto: ${produto.nome} </p>`;      
        resultado.innerHTML += `<p>Preço: ${produto.preco} </p>`;
        resultado.innerHTML += `<p>Quantidade: ${produto.quantidade} </p>`;
        resultado.innerHTML += `<hr></hr>`;
    }
}

//Botao clicado aciona
btnCalcular.addEventListener("click", function (){
    //Salvar os valores dos campos
    const nome = nomeInput.value.trim();
    const precoString = precoInput.value.trim();
    const quantidadeString = quantidadeInput.value.trim();

    //Verificar se todos os campos foram preenchidos
    if (nome == "" || precoString == "" || quantidadeString == ""){
        resultado.innerHTML = "<p>Erro: Preencha todos os campos</p>";
        return;
    }

    //Converter para number os valores
    const preco = Number(precoString);
    const quantidade = Number(quantidadeString);

    const valorInvalido = preco < 0 || quantidade < 0;

    if (valorInvalido ){
        resultado.innerHTML = "<p>Erro: Digite um preço ou quantidade válidos!</p>";
        return;
    }

    //salva os valores em produtos
    produtos.push({
        nome: nome,
        preco:preco,
        quantidade: quantidade
    })

    //percorrer os produtos
    listarProdutos();

    //limpar os campos
    nomeInput.value =  "";
    precoInput.value =  "";
    quantidadeInput.value =  "";


})

