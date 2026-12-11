// Variáveis dos inputs
const inputNome = document.getElementById("nome");
const inputSalario = document.getElementById("salario");
const inputAumentoPorcentagem = document.getElementById("aumento");

const btnCalcular = document.getElementById("cadastrar");
const resultado = document.getElementById("resultado");

//Quando o botao for clicado
btnCalcular.addEventListener("click", function(){
    //Salvar os valores dos campos
    const nome = inputNome.value.trim();
    const salarioString = inputSalario.value.trim();
    const aumentoString = inputAumentoPorcentagem.value.trim();

    //Verificar se todos os campos foram digitados
    if (nome == "" || salarioString == "" || aumentoString == "") {
        resultado.innerHTML = "<span id='erro'>Erro: Preencha todos os campos!</span>";
        return;
    }  
    //Converter salarioString e aumentoString para numero
    const salarioAtual = Number(salarioString);
    const porcentagem = Number(aumentoString);

    //Verificar se o número do Aumento está entre 0 e 100
    if (porcentagem < 0 || porcentagem > 100) {
        resultado.innerHTML = "<span id='erro'>Erro: Digite um valor entre 0 e 100</span>";
        return;
    }
    //Calcular o valor do aumento
    const valorAumento = salarioAtual*(porcentagem/100);

    //Calcular o novo salário
    const salarioNovo = salarioAtual + valorAumento;

    //Mostrar nome, valor do aumento e o salário atualizado
    resultado.innerHTML = `<p id='texto'>Nome: ${nome} </p>`;
    resultado.innerHTML += `<p id='texto'>Aumento: R$ ${valorAumento} </p>`;
    resultado.innerHTML += `<p id='texto'>Novo salário: R$ ${salarioNovo} </p>`;
})

