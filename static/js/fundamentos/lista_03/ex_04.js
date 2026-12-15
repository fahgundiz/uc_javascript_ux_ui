//Salvar variaveis de campo
const idadeInput = document.getElementById("idade");
const cadastroInput = document.getElementById("cadastro");
const contaInput = document.getElementById("conta");

const resultado = document.getElementById("resultado");

//salvar botao
const btnCalcular = document.getElementById("calcular");

//Botao acionado
btnCalcular.addEventListener("click", function (){
    //Pegar o valor dos campos
    const idadeString = idadeInput.value.trim();
    const cadastro = cadastroInput.value.trim();
    const conta = contaInput.value.trim();

    //Verificar campos preenchidos
    if (idadeString== "" || cadastro == "" || conta == ""){
        resultado.innerHTML = "Erro: Preencha todos os campos!";
        return;
    }

    //Converter para number
    const idade = Number(idadeString);
    const estaCadastrado = cadastro === 'true'? true : false;
    const possuiConta = conta === 'true' ? true : false;
    
    // teste
    console.log(estaCadastrado);
    console.log(possuiConta);

    //Adicionar verificar idade

    //Condicionais
    if (idade >= 18) {
        resultado.innerHTML += `<p>Idade: ${idade} | Maior de idade </p>`;
        if (estaCadastrado) {
            resultado.innerHTML += `<p>Cadastrado: ${estaCadastrado} </p>`;
            resultado.innerHTML += `<p>Cadastro realizado!</p>`;
            if (possuiConta){
                resultado.innerHTML += `<p>Possui conta: ${possuiConta} </p>`;
                resultado.innerHTML += `<p> Conta está liberada! </p>`;
            } else {
                resultado.innerHTML += `<p>Possui conta: ${possuiConta} </p>`;
                resultado.innerHTML += `<p> Conta está bloqueada! </p>`;
            }
        } else {
            resultado.innerHTML += `<p>Cadastrado: ${estaCadastrado} </p>`;
            resultado.innerHTML += `<p>Usuário não cadastrado!</p>`;

        }
    } else {
        resultado.innerHTML += `<p>Idade: ${idade} | Menor de idade </p>`;
        resultado.innerHTML += `<p>Cadastrado: ${estaCadastrado} </p>`;
        resultado.innerHTML += `<p>Possui conta: ${possuiConta} </p>`;
    }

})



/* <div class="exercicio">
<h1>Campos</h1>

<label for="idade">Digite sua idade:</label>
<input type="number" placeholder="18" id="idade">

<div class="select-container">
    <label for="cadastro">Realizou cadastro:</label>
    <select name="cadastro" id="cadastro">
        <option value="" disabled selected>Selecione uma opção</option>
        <option value="true">Sim</option>
        <option value="false">Não</option>

    </select>
</div>

<div class="select-container">
    <label for="conta">Conta bloqueada</label>
    <select name="conta" id="conta">
        <option value="" disabled selected>Selecione uma opção</option>
        <option value="true">Sim</option>
        <option value="false">Não</option>

    </select>
</div>

<button id="calcular">Verificar</button>

</div>
<div id="resultado" class="resultado">
<h1>Resultado aparece aqui</h1>
</div> */