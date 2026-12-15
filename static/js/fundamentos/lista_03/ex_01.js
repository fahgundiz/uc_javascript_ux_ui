//Salvar variáveis
const idadeInput = document.getElementById("idade");
const btnCalcular = document.getElementById("calcular");
const resultado = document.getElementById("resultado");
console.log("ola mundo")
btnCalcular.addEventListener("click", function (){
    //Pegar o valor do campo
    idadeString = idadeInput.value.trim();

    if (idadeString == "") {
        resultado.innerHTML = "<p>Erro: preencha todos os campos!<p>";
        return;
    }

    //Converter os valores
    const idade = Number(idadeString);

    if (idade >= 18) {
        resultado.innerHTML = "<h1>Maior de idade<h1>";
        resultado.innerHTML += `<p>Idade: ${idade} <p>`;
    } else {
        resultado.innerHTML = "<h1>Menor de idade<h1>";
        resultado.innerHTML += `<p>Idade: ${idade} <p>`;
    }

})
