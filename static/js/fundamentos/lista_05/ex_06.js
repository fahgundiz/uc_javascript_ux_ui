//variavel global nome pessoa
const nome = "Gabriel";


//criar variaveis botao
const btn = document.getElementById("calcular");

const resultado = document.getElementById("resultado");

//criar funcao mostrar informacoes
function mostrarInformacoes(){
    //declarar variavel local idade 
    const idade = 29;
    resultado.innerHTML = `<h1> Resultado </h1>`;
    resultado.innerHTML += `<p> Variável global acessada pela função: ${nome} </p>`;
    resultado.innerHTML += `<p> Variável local acessada pela função: ${idade} </p>`;
}

btn.addEventListener("click", mostrarInformacoes);