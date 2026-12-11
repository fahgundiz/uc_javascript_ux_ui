//Buscar os campos HTML e salvar em variáveis
const nomeImput = document.getElementById("nome");
const idadeImput = document.getElementById("idade");
const cidadeImput = document.getElementById("cidade");
const telefoneImput = document.getElementById("telefone");
const emailImput = document.getElementById("email");

//Botão e resposta
const btnCadastro = document.getElementById("cadastrar");
const resultado = document.getElementById("resultado");

//botao aciona
btnCadastro.addEventListener("click", function(){
    //Pegar os valores dos campos
    const nomeUsuario = nomeImput.value.trim();
    const idadeTextoUsuario = idadeImput.value.trim();
    const cidadeUsuario = cidadeImput.value.trim();
    const telefoneUsuario = telefoneImput.value.trim();
    const emailUsuario = emailImput.value.trim();

    //Verifica se os campos foram preenchidos
    if (nomeUsuario == "" || idadeTextoUsuario == "" || cidadeUsuario == "" || telefoneUsuario == "" || emailUsuario == "") {
        resultado.innerHTML = "<p id='erro'>Erro: preencha todos os campos! </p>"
        return;
    }
    
    //Converter os dados que precisam ser passados para numero
    const idadeUsuario = Number(idadeTextoUsuario);

    //Organizar os dados num objeto (dicionário em python)
    const usuario = {
        nome:  nomeUsuario,
        idade: idadeUsuario,
        cidade: cidadeUsuario,
        telefone: telefoneUsuario,
        email: emailUsuario
    }
    //Mostrar o objeto 

    resultado.innerHTML = `<p id='correto'> Objeto Usuário: </p>`;
    resultado.innerHTML += `<p id='texto'>Nome: ${usuario.nome} <p>`;
    resultado.innerHTML += `<p id='texto'>Idade: ${usuario.idade} <p>`;
    resultado.innerHTML += `<p id='texto'>Cidade: ${usuario.cidade} <p>`;
    resultado.innerHTML += `<p id='texto'>Telefone: ${usuario.telefone} <p>`;
    resultado.innerHTML += `<p id='texto'>E-mail: ${usuario.email} <p>`;

})