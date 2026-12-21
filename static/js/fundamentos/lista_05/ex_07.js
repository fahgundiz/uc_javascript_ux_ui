//criar variaveis
const btn = document.getElementById("calcular");
const resultado = document.getElementById("resultado");

function executarOperacoes(){
    function somarValor(num1, num2){
        return num1 + num2;
    }

    const resultadoSoma = somarValor(5,5);

    resultado.innerHTML = "<h1> Resultado funções: </h1>";
    resultado.innerHTML += `<p> ExecutarOperações: ${resultadoSoma}</p>`;


}

function executarCallback(funcao){
    funcao();
}

btn.addEventListener("click", function(){
    //chamar a funcao
    executarOperacoes();

    executarCallback(function()
    {
        resultado.innerHTML += `<p> ExecutarCallback: callback feito</p>`;
        return;

    });
})
