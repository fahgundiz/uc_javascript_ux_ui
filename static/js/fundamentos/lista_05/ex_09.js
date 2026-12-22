//Salvar os campos nas variaveis
const nomeInput = document.getElementById("nome");
const nota1Input = document.getElementById("nota1");
const nota2Input = document.getElementById("nota2");

//Botao calcular e resultado
const btnCalcular = document.getElementById("calcular");
const resultado = document.getElementById("resultado");

//criar o array de objetos
const estudantes = [];

//funcao media estudantes
function calcularMedia(num1, num2){
    return (num1 + num2)/2;
}

//funcao verificar situacao
function verificarSituacao(media){
    return media >= 7 ? "Aprovado": "Reprovado";
}

//funcao para listar os estudantes
function listarEstudantes(){
    for (const estudante of estudantes) {
        //limpar a tela
        resultado.innerHTML = "";

        //calcular a media do estudante
        const media = calcularMedia(estudante.nota1, estudante.nota2);
        //verificar se esta aprovado
        const aprovacao = verificarSituacao(media);

        
        resultado.innerHTML += `<h1>Resultado: ${aprovacao} </h1>`;  
        resultado.innerHTML += `<p>Estudante: ${estudante.nome} </p>`;      
        resultado.innerHTML += `<p>Nota 1: ${estudante.nota1} </p>`;
        resultado.innerHTML += `<p>Nota 2: ${estudante.nota2} </p>`;
        resultado.innerHTML += `<p>Média: ${media} </p>`;
        resultado.innerHTML += `<p></p>`;
    }
}

//Botao clicado aciona
btnCalcular.addEventListener("click", function (){
    //Salvar os valores dos campos
    const nome = nomeInput.value.trim();
    const nota1String = nota1Input.value.trim();
    const nota2String = nota2Input.value.trim();

    //Verificar se todos os campos foram preenchidos
    if (nome == "" || nota1String == "" || nota2String == ""){
        resultado.innerHTML = "<p>Erro: Preencha todos os campos</p>";
        return;
    }

    //Converter para number os valores
    const nota1 = Number(nota1String);
    const nota2 = Number(nota2String);

    //Verificar valores válidos de nota e frequenciaa
    const notaInvalida = nota1 < 0 || nota1 > 10 || nota2 < 0 || nota2 > 10;

    if (notaInvalida ){
        resultado.innerHTML = "<p>Erro: Digite uma nota entre 0 e 10</p>";
        return;
    }

    //salva os valores em estudantes
    estudantes.push({
        nome: nome,
        nota1:nota1,
        nota2: nota2
    })

    //percorrer os estudantes
    listarEstudantes();

    //limpar os campos
    nomeInput.value =  "";
    nota1Input.value =  "";
    nota2Input.value =  "";


})

