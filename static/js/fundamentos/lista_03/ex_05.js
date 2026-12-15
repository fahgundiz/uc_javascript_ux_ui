//Salvar variaveis de campo
const diaInput = document.getElementById("dia");

const resultado = document.getElementById("resultado");

//salvar botao
const btnCalcular = document.getElementById("calcular");

//Botao acionado
btnCalcular.addEventListener("click", function (){
    //Pegar o valor dos campos
    const diaString = diaInput.value.trim();


    //Verificar campos preenchidos
    if (diaString== "" ){
        resultado.innerHTML = "Erro: Preencha todos os campos!";
        return;
    }

    //Converter para number
    const dia = Number(diaString);


    resultado.innerHTML = "<h1>Resultado dia da semana:</h1>";
    //Switch case para os dias
    switch (dia){
        case 1:
            resultado.innerHTML += "Dia da semana: Domingo";
            break
        case 2:
            resultado.innerHTML += "Dia da semana: Segunda";
            break
        case 3:
            resultado.innerHTML += "Dia da semana: Terça";
            break
        case 4:
            resultado.innerHTML += "Dia da semana: Quarta";
            break
        case 5:
            resultado.innerHTML += "Dia da semana: Quinta";
            break
        case 6:
            resultado.innerHTML += "Dia da semana: Sexta";
            break
        case 7:
            resultado.innerHTML += "Dia da semana: Sábado";
            break

        default:
            resultado.innerHTML += "<p>Erro: Digite um número válido!<p>";

    }

    

})

