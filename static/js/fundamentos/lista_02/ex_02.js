// Declarar duas variáveis e armazenar valores diferentes nelas
const numero1Input = document.getElementById("numero1");
const numero2Input = document.getElementById("numero2");
const operadorInput = document.getElementById("operador");

const btnCalcular = document.getElementById("calcular");
const resultado = document.getElementById("resultado");
const explicacao = document.getElementById("explicacao");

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
    let numero1 = Number(numero1String);
    let numero2 = Number(numero2String);

    resultado.innerHTML = "<p>Resultado Operação(veja no console também)</p>";

    let valor;
    //Declarando switch e console.log
    console.log("Resultado da operação:")

    switch(operador) {
        
        case "+=":
            numero1 += numero2;
            valor = numero1;
            resultado.innerHTML += `<p>${valor}</p>`;
            console.log(valor);
            break

        case "-=":
            numero1 -= numero2;
            valor = numero1;
            resultado.innerHTML += `<p>${valor}</p>`;
            console.log(valor);
            break

        case "*=":
            numero1 *= numero2;
            valor = numero1;
            resultado.innerHTML += `<p>${valor}</p>`;
            console.log(valor);
            break

        case "/=":
            if (numero2 === 0) {
                const msgErro = "Erro: não é possível dividir por zero";
                resultado.innerHTML += `<p> ${msgErro} </p>`
                console.log(msgErro);
                return;
            }

            numero1 /= numero2;
            valor = numero1;
            resultado.innerHTML += `<p>${valor}</p>`;
            console.log(valor)
            break
        
        case "%=":
            if (numero2 === 0) {
                const msgErro = "Erro: não é possível dividir por zero";
                resultado.innerHTML += `<p> ${msgErro} </p>`
                console.log(msgErro);
                return;
            }
            numero1 %= numero2;
            valor = numero1;
            resultado.innerHTML += `<p>${valor}</p>`;
            console.log(valor)
            break

        default:
            const operacaoInvalida = "Operador inválido";
            resultado.innerHTML += `<p> ${operacaoInvalida} </p>`;
            console.log(operacaoInvalida);
    }

    explicacao.innerHTML = `<p>O sinal de atribuição simples(=) recebe o valor da direita <p>`;
    explicacao.innerHTML += `<p>O sinal de atribuição simplicada como (+=) o próprio valor recebe ele mesmo mais o valor a direita <p>`;
    explicacao.innerHTML += `<p>Exemplo: let numero1 = 3; let numero2 = 5; <p>`;
    explicacao.innerHTML += `<p>Exemplo: numero1 += numero2 numero1 recebe ele mesmo MAIS o valor de numero2 <p>`;
    explicacao.innerHTML += `<p>Exemplo: numero1 recebe 8 <p>`;
    explicacao.innerHTML += `<p>Exemplo: é a mesma coisa que escrever numero1 = numero1 + numero2; <p>`;
})

