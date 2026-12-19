//salvar variáveis
const baseInput = document.getElementById("base");
const alturaInput = document.getElementById("altura");
const dobroInput = document.getElementById("dobro");

const btn = document.getElementById("calcular");
const resultado = document.getElementById("resultado");

//funcao para calcular area
function calcularArea(base, altura){
    return base * altura
}
// funcao arrow dobro
const calcularDobro = numero => 2*numero

//chamar o o botao
btn.addEventListener("click", function(){
    //converter os valores dos inputs
    const baseString = baseInput.value.trim();
    const alturaString = alturaInput.value.trim();
    const dobroString = dobroInput.value.trim();

    //se nao forem preenchidos
    if (baseString == "" || alturaString == "" || dobroString == ""){
        resultado.innerHTML = "<p>Erro: preencha todos os campos!</p>";
        return;
    }

    //Converter para number
    const base = Number(baseString);
    const altura = Number(alturaString);
    const dobro = Number(dobroString);

    //chamar as funções
    const area = calcularArea(base, altura);

    const dobroNumero = calcularDobro(dobro)

    //mostrar o resultado
    resultado.innerHTML = "<h1>Resultado:</h1>";
    resultado.innerHTML += `<p>Área calculada: ${area}</p>`;
    resultado.innerHTML += `<p>Dobro do número: ${dobroNumero}</p>`;
    


})

    
    
    // <div class="exercicio">
    //     <h1>Verificação idade, conta e cadastro</h1>

    //     <label for="base">Digite a base:</label>
    //     <input type="number" placeholder="10" id="base">

    //     <label for="altura">Digite a altura:</label>
    //     <input type="number" placeholder="10" id="altura">

    //     <label for="dobro">Número para ser dobrado:</label>
    //     <input type="number" placeholder="10" id="dobro">
        

    //     <button id="calcular">Verificar</button>

    // </div>
    // <div id="resultado" class="resultado">
    //     <h1>Resultado aparece aqui</h1>
    // </div>