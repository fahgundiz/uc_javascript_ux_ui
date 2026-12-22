// Declarar duas variáveis e armazenar valores diferentes nelas
const numero1Input = document.getElementById("numero1");
const numero2Input = document.getElementById("numero2");
const operadorInput = document.getElementById("operador");

const btnCalcular = document.getElementById("calcular");
const resultado = document.getElementById("resultado");


//declarar funções para adicao, multiplicacao, divisao e subtracao
function somar (num1, num2){
    return num1 + num2
}

function subtrair(num1, num2){
    return num1 - num2;
}

function multiplicar(num1, num2){
    return num1 * num2;
}

function dividir (num1, num2){
    if (num2 === 0) {
    const msgErro = "Erro: não é possível dividir por zero";
    resultado.innerHTML += `<p> ${msgErro} </p>`
    console.log(msgErro);
    return;
    }
    return num1 / num2;  
}
//Verificar se os campos foram preenchidos
btnCalcular.addEventListener("click", function(){
    //Limpar as variáveis
    const numero1String = numero1Input.value.trim();
    const numero2String = numero2Input.value.trim();
    const operador = operadorInput.value.trim();

    if (numero1String == "" || numero2String == "" || operador == "") {
        resultado.innerHTML = "<p>Erro: Preencha todos os campos</p>";
        return;
    }

    //Transformar em Number
    const numero1 = Number(numero1String);
    const numero2 = Number(numero2String);

    resultado.innerHTML = "<p>Resultado Operação(veja no console também)</p>";

    let valor;
    //Declarando switch e console.log
    console.log("Resultado da operação:")
    switch(operador) {
        
        case "+":
            valor = somar(numero1, numero2);
            resultado.innerHTML += `<p>${valor}</p>`;
            console.log(valor);
            break

        case "-":
            valor = subtrair(numero1, numero2);
            resultado.innerHTML += `<p>${valor}</p>`;
            console.log(valor);
            break

        case "*":
            valor = multiplicar(numero1, numero2);
            resultado.innerHTML += `<p>${valor}</p>`;
            console.log(valor);
            break

        case "/":

            valor = dividir(numero1, numero2)
            if (valor) {
                resultado.innerHTML += `<p>${valor}</p>`;
                console.log(valor)    
            }
            break
            
        default:
            const operacaoInvalida = "Operador inválido";
            resultado.innerHTML += `<p> ${operacaoInvalida} </p>`;
            console.log(operacaoInvalida);
    }
})

