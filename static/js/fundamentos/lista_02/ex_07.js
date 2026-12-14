//Salvar os campos nas variaveis
const nomeInput = document.getElementById("nome");
const nota1Input = document.getElementById("nota1");
const nota2Input = document.getElementById("nota2");
const frequenciaInput = document.getElementById("frequencia");

//Botao calcular e resultado
const btnCalcular = document.getElementById("calcular");
const resultado = document.getElementById("resultado");

btnCalcular.addEventListener("click", function (){
    //Salvar os valores dos campos
    const nome = nomeInput.value.trim();
    const nota1String = nota1Input.value.trim();
    const nota2String = nota2Input.value.trim();
    const frequenciaString = frequenciaInput.value.trim();

    //Verificar se todos os campos foram preenchidos
    if (nome == "" || nota1String == "" || nota2String == "" || frequenciaString == ""){
        resultado.innerHTML = "<p>Erro: Preencha todos os campos</p>";
        return;
    }

    //Converter para number os valores
    const nota1 = Number(nota1String);
    const nota2 = Number(nota2String);
    const frequencia = Number(frequenciaString);

    //Verificar valores válidos de nota e frequenciaa
    const notaInvalida = nota1 < 0 || nota1 > 10 || nota2 < 0 || nota2 > 10;
    const frequenciaInvalida = frequencia < 0 || frequencia > 100;

    if (notaInvalida || frequenciaInvalida){
        resultado.innerHTML = "<p>Erro: Digite uma nota entre 0 e 10</p>";
        resultado.innerHTML += "<p>Erro: Digite uma frequência entre 0 e 100</p>";
        return;
    }
    // definir media
    const media = (nota1 + nota2)/2;

    //Condição para ser aprovado
    //Aprovado: media >= 7 && frequencia >= 75
    const aprovado = media >= 7 && frequencia >= 75;

    if (aprovado){
        resultado.innerHTML = "<h1>Resultado: aprovado!</h1>";
        resultado.innerHTML += `<p>Nota 1: ${nota1} </p>`;
        resultado.innerHTML += `<p>Nota 2: ${nota2} </p>`;
        resultado.innerHTML += `<p>Média: ${media} </p>`;
        resultado.innerHTML += `<p>Frequência: ${frequencia}% </p>`;
    } else {
        resultado.innerHTML = "<h1>Resultado: reprovado!</h1>";
        resultado.innerHTML += `<p>Nota 1: ${nota1} </p>`;
        resultado.innerHTML += `<p>Nota 2: ${nota2} </p>`;
        resultado.innerHTML += `<p>Média: ${media} </p>`;
        resultado.innerHTML += `<p>Frequência: ${frequencia}% </p>`;
    }
})




// <div class="exercicio">
    //     <h1>Verificação de aprovação de estudante</h1>

    //     <label for="nome">Nome: </label>
    //     <input type="text" placeholder="Gabriel" id="nome">
        
    //     <label for="nota1">Nota 1:</label>
    //     <input type="number" placeholder="10" id="nota1">

    //     <label for="nota2">Nota 2:</label>
    //     <input type="number" placeholder="10" id="nota2">
        
    //     <label for="frequencia">Frequência (%):</label>
    //     <input type="number" placeholder="80">



    //     <button id="calcular">Calcular</button>

    // </div>
    // <div id="resultado" class="resultado">

    // </div>