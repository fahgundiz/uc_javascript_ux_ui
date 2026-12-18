//salvar variáveis
const nomeInput = document.getElementById("nome");
const nota1Input = document.getElementById("nota1");
const nota2Input = document.getElementById("nota2");

const btn = document.getElementById("calcular");
const resultado = document.getElementById("resultado");


//função para calcular média
function calcularMedia(nota1, nota2){
    return (nota1 + nota2)/2
}

//funcao para verificar aprovacao
function verificarSituacao(media){
    if (media >=7) {
        return "Aprovado";
    } else {
        return "Reprovado";
    }
}

//Botao acionado
btn.addEventListener("click", function(){
    //salvar os valores dos campos
    const nome = nomeInput.value.trim();
    const nota1String = nota1Input.value.trim();
    const nota2String = nota2Input.value.trim();

    //verificar se todos os campos foram preenchidos
    if (nome == "" || nota1String == "" || nota2String == "") {
        resultado.innerHTML= "Erro: Preencha todos os campos!";
        return;
    }

    //converter os valores para number
    const nota1 = Number(nota1String);
    const nota2 = Number(nota2String);

    //adicionar verificacao intervalo valido de notas

    //chamar as funcoes e armazenar seus valores
    const media = calcularMedia(nota1, nota2);

    const msgSituacação = verificarSituacao(media);


    //Mostrar os resultados
    resultado.innerHTML = "<h1>Resultado estudante:</h1>"
    resultado.innerHTML += `<p>Nome: ${nome} </p>`;
    resultado.innerHTML += `<p>Nota 1: ${nota1} </p>`;
    resultado.innerHTML += `<p>Nota 2: ${nota2} </p>`;
    resultado.innerHTML += `<p>Média: ${media} </p>`;
    resultado.innerHTML += `<p>Situação: ${msgSituacação} </p>`;
})




// <div class="exercicio">
    //     <h1>Verificação de aprovação de estudante</h1>

    //     <label for="nome">Nome: </label>
    //     <input type="text" placeholder="Gabriel" id="nome">
        
    //     <label for="nota1">Nota 1:</label>
    //     <input type="number" placeholder="10" id="nota1">

    //     <label for="nota2">Nota 2:</label>
    //     <input type="number" placeholder="10" id="nota2">
        

    //     <button id="calcular">Calcular</button>

    // </div>
    // <div id="resultado" class="resultado">

    // </div>