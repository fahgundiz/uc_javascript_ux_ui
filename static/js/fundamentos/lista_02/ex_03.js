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
        
        case ">":
            valor = numero1 > numero2;
            resultado.innerHTML += `<p>${valor}</p>`;
            explicacao.innerHTML = `<p> O sinal de ">" compara se um valor é maior que o outro <p>`;
            explicacao.innerHTML += `<p> retorna true se verdadeiro e false se falso <p>`;
            console.log(valor);
            break

        case "<":
            valor = numero1 < numero2;
            resultado.innerHTML += `<p>${valor}</p>`;
            explicacao.innerHTML = `<p> O sinal de "<" compara se um valor é menor que o outro <p>`;
            explicacao.innerHTML += `<p> retorna true se verdadeiro e false se falso <p>`;
            console.log(valor);
            break

        case ">=":
            valor = numero1 >= numero2;
            resultado.innerHTML += `<p>${valor}</p>`;
            explicacao.innerHTML = `<p> O sinal de ">=" compara se um valor é maior ou igual que o outro <p>`;
            explicacao.innerHTML += `<p> retorna true se verdadeiro e false se falso <p>`;
            console.log(valor);
            break

        case "<=":
            valor = numero1 <= numero2;
            resultado.innerHTML += `<p>${valor}</p>`;
            explicacao.innerHTML = `<p> O sinal de "<=" compara se um valor é menor ou igual que o outro <p>`;
            explicacao.innerHTML += `<p> retorna true se verdadeiro e false se falso <p>`;
            console.log(valor)
            break
        
        case "==":
            valor = numero1 == numero2;
            resultado.innerHTML += `<p>${valor}</p>`;
            explicacao.innerHTML = `<p> O sinal de "==" (igualdade aproximada) compara se os dois valores tem o mesmo valor (ignorando o tipo do dado) <p>`;
            explicacao.innerHTML += `<p> retorna true se verdadeiro e false se falso <p>`;
            console.log(valor)
            break

        case "===":
            valor = numero1 === numero2;
            resultado.innerHTML += `<p>${valor}</p>`;
            explicacao.innerHTML = `<p> O sinal de "===" (igualdade estrita) compara se os dois valores tem o mesmo valor e mesmo tipo <p>`;
            explicacao.innerHTML += `<p> retorna true se verdadeiro e false se falso <p>`;
            console.log(valor)
            break
        case "!=":
            valor = numero1 != numero2;
            resultado.innerHTML += `<p>${valor}</p>`;
            explicacao.innerHTML = `<p> O sinal de "!=" (desigualdade flexível) compara se os dois valores não possuem o mesmo valor (ignorando o tipo do dado) <p>`;
            explicacao.innerHTML += `<p> retorna true se verdadeiro e false se falso <p>`;
            console.log(valor)
            break
        case "!==":
            valor = numero1 !== numero2;
            resultado.innerHTML += `<p>${valor}</p>`;
            explicacao.innerHTML = `<p> O sinal de "!==" (desigualdade estrita) compara se os dois valores são diferentes ou são de tipos diferentes <p>`;
            explicacao.innerHTML += `<p> retorna true se verdadeiro e false se falso <p>`;
            console.log(valor)
            break

        default:
            const operacaoInvalida = "Operador inválido";
            resultado.innerHTML += `<p> ${operacaoInvalida} </p>`;
            console.log(operacaoInvalida);
    }

})

