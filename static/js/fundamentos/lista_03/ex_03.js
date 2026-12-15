//Salvar os campos nas variaveis
const notaInput = document.getElementById("nota");

//Botao calcular e resultado
const btnCalcular = document.getElementById("calcular");
const resultado = document.getElementById("resultado");

btnCalcular.addEventListener("click", function (){
    //Salvar os valores dos campos
    const notaString = notaInput.value.trim();

    //Verificar se todos os campos foram preenchidos
    if (notaString == "" ){
        resultado.innerHTML = "<p>Erro: Preencha todos os campos</p>";
        return;
    }

    //Converter para number os valores
    const nota = Number(notaString);


    //Verificar valores válidos de nota e frequenciaa
    const notaInvalida = nota < 0 || nota > 10 

    if (notaInvalida){
        resultado.innerHTML = "<p>Erro: Digite uma nota entre 0 e 10</p>";
        return;
    }

    const notaExcelente = nota >= 9;
    const notaAprovacao = nota >= 7;
    const notaRecuperacao = nota >= 5;
    const notaReprovacao = nota < 5;

    if (notaExcelente){
        resultado.innerHTML = "<h1>Resultado nota</h1>";
        resultado.innerHTML = `<p>Nota: ${nota}</p>`;
        resultado.innerHTML = `<p>Desempenho: Excelente </p>`;

    } else if (notaAprovacao) {
        resultado.innerHTML = "<h1>Resultado nota</h1>";
        resultado.innerHTML = `<p>Nota: ${nota}</p>`;
        resultado.innerHTML = `<p>Desempenho: Aprovado </p>`;
    } else if (notaRecuperacao) {
        resultado.innerHTML = "<h1>Resultado nota</h1>";
        resultado.innerHTML = `<p>Nota: ${nota}</p>`;
        resultado.innerHTML = `<p>Desempenho: Recuperação </p>`;    
    } else {
        resultado.innerHTML = "<h1>Resultado nota</h1>";
        resultado.innerHTML = `<p>Nota: ${nota}</p>`;
        resultado.innerHTML = `<p>Desempenho: Reprovação </p>`;    
    }

})
