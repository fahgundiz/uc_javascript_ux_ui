//Salvar as variáveis
const idadeInput = document.getElementById("idade");
const ingressoInput = document.getElementById("conta");

const btnVerificar = document.getElementById("calcular");

const resultado = document.getElementById("resultado");

// QUando o botao for clicado
btnVerificar.addEventListener("click", function (){
    //Converter os valores das variáveis
    const idadeString = idadeInput.value.trim();
    const ingresso = ingressoInput.value.trim();

    //adicionar verificar se os campos estao preenchidos
})


/* <div class="exercicio">
<h1>Verificação idade e ingresso</h1>

<label for="idade">Digite sua idade:</label>
<input type="number" placeholder="18" id="idade">

<div class="select-container">
    <label for="conta">Possui ingresso</label>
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