// Declarar duas variáveis e armazenar valores diferentes nelas
const numero1Input = document.getElementById("numero1");
const operadorInput = document.getElementById("operador");
const aprovadoInput = document.getElementById("aprovado");

const btnCalcular = document.getElementById("calcular");
const resultado = document.getElementById("resultado");
const explicacao = document.getElementById("explicacao");

//Verificar se os campos foram preenchidos
btnCalcular.addEventListener("click", function(){
    //Limpar as variáveis
    const numero1String = numero1Input.value.trim();
    const operador = operadorInput.value.trim();
    const aprovado = aprovadoInput.value.trim();

    if (numero1String == "" || operador == "" || aprovado == "") {
        resultado.innerHTML = "<p>Erro: Preencha todos os campos</p>";
        return;
    }

    //Transformar em Number
    let idade = Number(numero1String);

    resultado.innerHTML = "<p>Resultado Operação(veja no console também)</p>";

    let valor;
    //Declarando switch e console.log
    console.log("Resultado da operação:")

    switch(operador) {
          
        case "&&":
            valor = idade >= 18 && aprovado;
            resultado.innerHTML += "<p> idade >= 18 && aprovado</p>";
            resultado.innerHTML += `<p>${valor}</p>`;
            console.log(valor)
            break
        case "||":
            valor = idade >= 18 || aprovado;
            resultado.innerHTML += "<p> idade >= 18 || aprovado</p>";
            resultado.innerHTML += `<p>${valor}</p>`;
            console.log(valor)
            break
        case "!":
            valor = idade >= 18 && !aprovado;
            resultado.innerHTML += "<p> idade >= 18 && !aprovado</p>";
            resultado.innerHTML += `<p>${valor}</p>`;
            console.log(valor)
            break
        default:
            const operacaoInvalida = "Operador inválido";
            resultado.innerHTML += `<p> ${operacaoInvalida} </p>`;
            console.log(operacaoInvalida);
    }

})

