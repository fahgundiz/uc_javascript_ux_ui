//     <div class="exercicio">
//         <h1>Dia da semana</h1>

//         <label for="numero">Digite um número:</label>
//         <input type="number" placeholder="1" id="numero">

//         <button id="calcular">Verificar</button>

//     </div>
//     <div id="resultado" class="resultado">
//         <h1>Resultado aparece aqui</h1>
//     </div>

// </div>

//buscar variaveis
const numeroInput = document.getElementById("numero");
const resultado = document.getElementById("resultado");
const  btn = document.getElementById("calcular");

//funcao verificarNumero
function verificarNumero(numero){
    if (numero > 0){
        return "positivo"
    } else if (numero < 0) {
        return "negativo"
    } else {
        return "zero"
    }
}

//botao clicado
btn.addEventListener("click", function () {
    //salvar valor dos campos

    const numeroString = numeroInput.value.trim();
    
    if (numeroString == ""){
        resultado.innerHTML = "<p>Erro: preencha todos os campos!</p>";
        return;
    }

    //converter para number
    const numero = Number(numeroString);

    const resultadoFuncao = verificarNumero(numero);

    resultado.innerHTML = "<h1> Resultado: </h1>";
    resultado.innerHTML += `<p> Número : ${numero} </p>`;
    resultado.innerHTML += `<p> classificação : ${resultadoFuncao} </p>`;
})