///salvar variáveis
const nomeInput = document.getElementById("nome");
const btnExecutar = document.getElementById("calcular");
const resultado = document.getElementById("resultado");

//função responsável por mostrar o nome
function saudacao (nome){
    const mensagem = `Olá, ${nome}`;

    return mensagem;
}


//Quando o botão é clicaddo
btnExecutar.addEventListener("click", function () {
    //verificar se os campos foram preenchidos
    const nome = nomeInput.value.trim();

    if (nome == ""){
        resultado.innerHTML = "<p>Erro: Preencha todos os campos!</p>"
        return;
    }

    //Chamar a funcao para mostrar a mensagem com o nome digitado
    const resultadoSaudacao = saudacao(nome);

    resultado.innerHTML = `<h1> Resultado saudação digitado:</h1>`;
    resultado.innerHTML += `<p> ${resultadoSaudacao} </p>`;

    //chamar a funcao mais 3 vezes com nomes diferentes
    let nomes = ["Azazel", "Roberto", "Laura"];
    resultado.innerHTML += `<h1> Resultado saudação 3 nomes diferentes:</h1>`;
    for (let i=0; i< nomes.length; i++){
        const resultadoSaudacao = saudacao(nomes[i]);
        resultado.innerHTML += `<p> ${resultadoSaudacao} </p>`;
    }

})



// <div class="exercicio">
    //     <h1>Executar saudação</h1>
        
    //     <label for="nome">Digite o nome:</label>
    //     <input type="text" id="nome">
        

    //     <button id="calcular">Executar</button>

    // </div>
    // <div id="resultado" class="resultado">

    // </div>