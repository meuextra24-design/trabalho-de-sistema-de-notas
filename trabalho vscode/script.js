// Dicionário para armazenar alunos e suas notas
let turma = {};

// Cadastrar aluno
function cadastrarAluno() {
    const nome = document.getElementById("nomeAluno").value.trim();
    if (!nome) {
        alert("Digite o nome do aluno!");
        return;
    }
    if (turma[nome]) {
        alert("Aluno já cadastrado!");
        return;
    }
    turma[nome] = [];
    alert(`Aluno ${nome} cadastrado com sucesso!`);
    document.getElementById("nomeAluno").value = "";
}

// Adicionar nota
function adicionarNota() {
    const nome = document.getElementById("nomeAlunoNota").value.trim();
    const notaInput = document.getElementById("nota").value;
    const nota = parseFloat(notaInput);

    if (!nome) {
        alert("Digite o nome do aluno!");
        return;
    }

    if (!turma[nome]) {
        alert("Aluno não encontrado!");
        return;
    }

    if (isNaN(nota) || nota < 0 || nota > 10) {
        alert("Nota inválida! Digite entre 0 e 10.");
        return;
    }

    if (turma[nome].length >= 3) {
        alert("Este aluno já possui 3 notas!");
        return;
    }

    turma[nome].push(nota);
    alert(`Nota ${nota} adicionada a ${nome}`);
    document.getElementById("nota").value = "";
}

// Calcular média
function calcularMedia(notas) {
    if (notas.length === 0) return 0;
    const soma = notas.reduce((a, b) => a + b, 0);
    return soma / notas.length;
}

// Retornar situação
function situacaoAluno(media) {
    return media >= 6 ? "Aprovado" : "Reprovado";
}

// Listar todos os alunos
function listarAlunos() {
    const lista = document.getElementById("listaAlunos");
    lista.innerHTML = "";

    for (const aluno in turma) {
        const notas = turma[aluno];
        const media = calcularMedia(notas);
        const situacao = situacaoAluno(media);
        const li = document.createElement("li");
        li.textContent = `${aluno} | Notas: ${notas.join(", ")} | Média: ${media.toFixed(2)} | ${situacao}`;
        lista.appendChild(li);
    }
}

// Buscar aluno
function buscarAluno() {
    const nome = document.getElementById("buscarAluno").value.trim();
    const resultado = document.getElementById("resultadoBusca");
    resultado.innerHTML = "";

    if (!nome || !turma[nome]) {
        resultado.textContent = "Aluno não encontrado!";
        return;
    }

    const notas = turma[nome];
    const media = calcularMedia(notas);
    const situacao = situacaoAluno(media);

    resultado.textContent = `Aluno: ${nome} | Notas: ${notas.join(", ")} | Média: ${media.toFixed(2)} | ${situacao}`;
}
