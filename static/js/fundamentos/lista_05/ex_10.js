// salvar as variáveis
const temperaturaInput = document.getElementById("temperatura");
const opcaoInput = document.getElementById("operador");

const btn = document.getElementById("calcular");
const resultado = document.getElementById("resultado");

//funcao celsius para fahrenhei
function celsiusParaFahrenheit(temperatura){
    return temperatura * 1.8 + 32;
}

//funcao fahrenheit para celsius
function fahrenheitParaCelsius(temperatura){
    return (temperatura-32)*(5/9);
}


btn.addEventListener("click", function(){
    const temperaturaString = temperaturaInput.value.trim();
    const opcaoString = opcaoInput.value.trim();

    if (temperaturaInput == "" || opcaoString == ""){
        resultado.innerHTML = "<h1>Erro: Preencha todos os campos!</h1>";
        return;
    }

    //converter para number
    const temperatura = Number(temperaturaString);


    switch (opcaoString){
        case "1":
            let temperaturaResultado = celsiusParaFahrenheit(temperatura);
            resultado.innerHTML += `<p> Temperatura em Fahrenheit: ${temperaturaResultado} </p>`;
            break;
        case "2":
            let temperaturaResultad = fahrenheitParaCelsius(temperatura);
            resultado.innerHTML += `<p> Temperatura em Celsius: ${temperaturaResultad} </p>`;

            break;
        default:
            resultado.innerHTML = "<h1>Erro: Selecione uma opção válida!</h1>";
    }

})