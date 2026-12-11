// Variáveis dos campos de input do exercício
const btnSalvar = document.getElementById("cadastrar");
const nome = document.getElementById("nome");
const idade = document.getElementById("idade");
const curso = document.getElementById("curso");
const instituicao = document.getElementById("instituicao");
const resultado = document.getElementById("resultado");

// Quando o botão "salvar" for acionado pelo clique
btnSalvar.addEventListener("click", function (){
    if (nome.value == "" || idade.value == "" || curso.value == "" || instituicao.value == "" ) {
        resultado.textContent = "Erro: Preencha todos os campos!"
        return;
    }   
    //Convertendo os valores númericos
    const idadeEstudante = Number(idade.value);

    // Armazenando as informações num objeto(dicionário em python)
    const estudante = {
        "nome": nome.value,
        "idade": idadeEstudante,
        "curso":curso.value,
        "instituicao":instituicao.value
    }
    //Mostrando os valores salvos
    resultado.innerHTML = `Dados do Estudante: <br>`;
    resultado.innerHTML +=  `Nome: ${estudante.nome}<br>`;
    resultado.innerHTML +=  `Idade: ${estudante.idade}<br>`;
    resultado.innerHTML +=  `Curso: ${estudante.curso}<br>`;
    resultado.innerHTML +=  `Instituição de ensino: ${estudante.instituicao}`;

})

