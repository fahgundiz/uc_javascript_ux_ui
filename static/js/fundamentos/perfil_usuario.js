//armazenar os campos digitados nos inputs e botao
const inputNome = document.getElementById("nome");
const inputIdade = document.getElementById("idade");
const inputCidade = document.getElementById("cidade");
const inputProfissao = document.getElementById("profissao");

const resultado = document.getElementById("resultado");
const btnSalvar = document.getElementById("cadastrar");

//Verificar se os campos foram preenchidos 
btnSalvar.addEventListener("click", function(){
    //Salvar os valores dos inputs e limpando espaços com trim()
    const nome = inputNome.value.trim();
    const idadeTexto = inputIdade.value.trim();
    const cidade = inputCidade.value.trim();
    const profissao = inputProfissao.value.trim();

    if (nome == "" || idadeTexto == "" || cidade == "" || profissao == ""){
        resultado.innerHTML = "<span id='erro'>Erro: Preencha todos os campos!</span>"
        return;
    }

    //Convertendo o valor de idade
    const idade = Number(idadeTexto);

    console.log(idade);

    //Verificando o tipo das variáveis
    const tipo_nome = typeof(nome);
    const tipo_idade = typeof(idade);
    const tipo_cidade = typeof(cidade);
    const tipo_profissao = typeof(profissao);

    console.log(tipo_idade)

    //Criando a resposta no paragrafo "resultado"
    resultado.innerHTML = `<p id='correto'>Dados do usuário<p>`;
    resultado.innerHTML += `<p id='texto'>Nome: ${nome} Tipo: ${tipo_nome} </p>`;
    resultado.innerHTML += `<p id='texto'>Idade: ${idade} Tipo: ${tipo_idade} </p>`;
    resultado.innerHTML += `<p id='texto'>Cidade: ${cidade} Tipo: ${tipo_cidade} </p>`;
    resultado.innerHTML += `<p id='texto'>Profissão: ${profissao} Tipo: ${tipo_profissao} </p>`;

})



