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
    const nome = nomeImput.value.trim();
    const idadeTexto = idadeImput.value.trim();
    const cidade = cidadeImput.value.trim();
    const telefone = telefoneImput.value.trim();
    const email = emailImput.value.trim();

    //Verifica se os campos foram preenchidos
    if (nome == "" || idadeTexto == "" || cidade == "" || telefone == "" || email == "") {
        resultado.innerHTML = "<p id='erro'>Erro: preencha todos os campos! </p>"
        return;
    }
    
    //Converter os dados que precisam ser passados para numero
    const idade = Number(idadeTexto);

    //Organizar os dados num objeto (dicionário em python)
    const usuario = {
        nome:  
    }

})