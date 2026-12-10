let nome = "Gabriel";
let idade = 29;
let profissao = "Apostador profissional"

// Substituir os campos com os valores
let nomeCampo = document.getElementById("nome");
let idadeCampo = document.getElementById("idade");
let profissaoCampo = document.getElementById("profissao");

nomeCampo.textContent = `Nome: ${nome}`;
idadeCampo.textContent = `Idade: ${idade}`;
profissaoCampo.textContent = `Profissão: ${profissao}`;

// Mostrando as variáveis com console.log
console.log("Variavéis declaradas")
console.log(`Nome: ${nome}`)
console.log(`Idade: ${idade}`)
console.log(`Profissão: ${profissao}`)

// Atualizando os valores de duas variáveis
nome = "Frederico";
idade = 100;
profissao = "Desenvolvedor de Software";

//Criando variáveis para os novos valores
let nomeCampoAtualizado = document.getElementById("nome_alterado");
let idadeCampoAtualizado = document.getElementById("idade_alterado");
let profissaoCampoAtualizado = document.getElementById("profissao_alterado");

//Atualizando seus valores
nomeCampoAtualizado.textContent = `Nome: ${nome}`;
idadeCampoAtualizado.textContent = `Idade: ${idade}`;
profissaoCampoAtualizado.textContent = `Profissão: ${profissao}`

// Mostrando as variáveis redeclaradas com console.log
console.log("")
console.log("Variavéis redeclaradas")
console.log(`Nome: ${nome}`)
console.log(`Idade: ${idade}`)
console.log(`Profissão: ${profissao}`)