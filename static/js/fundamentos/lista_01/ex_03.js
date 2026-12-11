// Declarar variáveis
let texto = "Aqui tem um texto";
let numero = 67;
let booleano = true;
let valor_ausente = null;
let variavel_sem_inicializacao;

let tipo_texto = typeof(texto);
let tipo_numero = typeof(numero);
let tipo_booleano = typeof(booleano);
let tipo_valor_ausente = typeof(valor_ausente);
let tipo_variavel_sem_inicializacao = typeof(variavel_sem_inicializacao);


// Mostrar valores no console
console.log("Mostrar valores das variavéis e seus tipos");
console.log(`Variável: ${texto} Tipo: ${tipo_texto}`);
console.log(`Variável: ${numero} Tipo: ${tipo_numero}`);
console.log(`Variável: ${booleano} Tipo: ${tipo_booleano}`);
console.log(`Variável: ${valor_ausente} Tipo: ${tipo_valor_ausente}`);
console.log(`Variável: ${tipo_variavel_sem_inicializacao} Tipo: ${tipo_variavel_sem_inicializacao}`);


// Mostrar no html
const textoCampo = document.getElementById("texto");
textoCampo.textContent += ` ${texto} Tipo: ${tipo_texto}`;

const numeroCampo = document.getElementById("numero");
numeroCampo.textContent += ` ${numero} Tipo: ${tipo_numero}`;

const booleanoCampo = document.getElementById("boolean");
booleanoCampo.textContent += `  ${booleano} Tipo: ${tipo_booleano}`;

const valor_ausenteCampo = document.getElementById("none");
valor_ausenteCampo.textContent += ` ${valor_ausente} Tipo: ${tipo_valor_ausente}` 

const variavel_sem_inicializacaoCampo = document.getElementById("variavel_sem_inicializacao");
variavel_sem_inicializacaoCampo.textContent += ` ${tipo_variavel_sem_inicializacao} Tipo: ${tipo_variavel_sem_inicializacao}`