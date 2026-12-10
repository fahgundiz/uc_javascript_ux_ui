// Pegar todos os items com dropdown
const itens = document.querySelectorAll('.item');

// Percorrer um loop para cada item
itens.forEach(function(item){
    // Procura o botao do item atual
    const botao = item.querySelector('.btn-menu');
    
    // O botão espera o click pra fazer...
    botao.addEventListener('click', function(){
        fecharTodos(item)
        // Adiciona ou retira a classe open no botão
        const aberto = item.classList.toggle('open');
        
        // Adiciona true ou false no aria expanded 
        botao.setAttribute('aria-expanded', aberto);
    })
})

// Função para fechar todos os itens menos o clicado
function fecharTodos(excecao){
    itens.forEach(function(item){
        if (item === excecao) return;
        item.classList.remove('open');
        item.querySelector('.btn-menu').setAttribute('aria-expanded', 'false');
    });
}

// Fechar o menu ao clicar fora
// Procura por um clique na pagina toda -> evento é o objeto com as informações sobre o clique 
document.addEventListener('click', function(evento){
    // target é o elemento do clique (link <a> ou body)
    // closest procura um elemento que tenha a classe item na arvore DOM -> auditoria, li, ul .dropdown, li.item se achar retorna true, senao falso
    //! -> inverte a logica, quando clicar em elemento que nao tenha a classe .item  o falso vira true e entra no IF
    if (!evento.target.closest('.item')){
        fecharTodos()
    }
})

//Fechar o menu com ESC
// A página espera pelo clique de uma tecla, evento é objeto com as informações da tecla 
document.addEventListener('keydown', function(evento){
    //Caso a tecla seja o Esc que é o escape entra na condicional
    if (evento.key === 'Escape'){
        fecharTodos();
    }
})

// Abre ou fecha o hamburguer no celular
const burguer = document.querySelector('.burguer');
const header = document.querySelector('.nav-container')
//Menu hamburguer espara um clique
burguer.addEventListener('click', function(){
    const aberto = header.classList.toggle('menu-open')
    burguer.setAttribute('aria-expanded', aberto);
})