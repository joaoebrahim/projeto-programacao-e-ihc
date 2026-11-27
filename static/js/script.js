// ===== JavaScript do StudyPlan =====
// O site funciona sem JavaScript; aqui ficam só melhorias de uso.

// 1. Confirmação antes de excluir.
// Qualquer formulário com o atributo data-confirmar pergunta antes de enviar.
// (O texto vem de um atributo e não é montado dentro do código, então
// um nome de matéria com aspas não quebra nem injeta código.)
document.querySelectorAll("form[data-confirmar]").forEach((formulario) => {
    formulario.addEventListener("submit", (evento) => {
        if (!confirm(formulario.dataset.confirmar)) {
            evento.preventDefault();
        }
    });
});

// 2. Botão "Mostrar" senha.
document.querySelectorAll("[data-mostrar-senha]").forEach((botao) => {
    const campo = document.getElementById(botao.dataset.mostrarSenha);
    botao.addEventListener("click", () => {
        const mostrando = campo.type === "text";
        campo.type = mostrando ? "password" : "text";
        botao.setAttribute("aria-pressed", String(!mostrando));
        botao.innerHTML = mostrando
            ? '<i class="bi bi-eye" aria-hidden="true"></i> Mostrar'
            : '<i class="bi bi-eye-slash" aria-hidden="true"></i> Esconder';
    });
});

// 3. Avisa na hora se as duas senhas do cadastro estão diferentes.
const senha = document.getElementById("senha");
const senha2 = document.getElementById("senha2");
const dicaSenha2 = document.getElementById("dica-senha2");
if (senha && senha2 && dicaSenha2) {
    const conferirSenhas = () => {
        if (!senha2.value) {
            dicaSenha2.textContent = "Digite a mesma senha de novo.";
            dicaSenha2.className = "form-text";
        } else if (senha.value === senha2.value) {
            dicaSenha2.textContent = "As senhas são iguais.";
            dicaSenha2.className = "form-text text-success-emphasis";
        } else {
            dicaSenha2.textContent = "As senhas ainda estão diferentes.";
            dicaSenha2.className = "form-text text-danger-emphasis";
        }
    };
    senha.addEventListener("input", conferirSenhas);
    senha2.addEventListener("input", conferirSenhas);
}

// 4. Formulário Registrar/Editar estudo.
const formRegistro = document.getElementById("form-registro");
if (formRegistro) {
    // 4a. Botões "Hoje" e "Ontem" preenchem a data e ficam marcados.
    const campoData = document.getElementById("data");
    const atalhos = document.querySelectorAll("[data-data]");
    const marcarAtalho = () => {
        atalhos.forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.data === campoData.value)));
    };
    atalhos.forEach((botao) => {
        botao.addEventListener("click", () => {
            campoData.value = botao.dataset.data;
            marcarAtalho();
        });
    });
    campoData.addEventListener("input", marcarAtalho);
    marcarAtalho();

    // 4b. Mostra o tempo total escrito por extenso enquanto a pessoa digita.
    const horas = document.getElementById("horas");
    const minutos = document.getElementById("minutos");
    const total = document.getElementById("tempo-total");
    const mostrarTotal = () => {
        const h = parseInt(horas.value, 10) || 0;
        const m = parseInt(minutos.value, 10) || 0;
        if (h === 0 && m === 0) {
            total.textContent = "Ex.: 1 hora e meia = 1 hora e 30 minutos.";
            return;
        }
        const partes = [];
        if (h) partes.push(h === 1 ? "1 hora" : h + " horas");
        if (m) partes.push(m === 1 ? "1 minuto" : m + " minutos");
        total.textContent = "Total: " + partes.join(" e ") + ".";
    };
    horas.addEventListener("input", mostrarTotal);
    minutos.addEventListener("input", mostrarTotal);
    mostrarTotal();

    // 4c. Acertos não pode passar de exercícios feitos (aviso do navegador).
    const feitos = document.getElementById("exercicios");
    const certos = document.getElementById("acertos");
    const conferirAcertos = () => {
        const f = parseInt(feitos.value, 10) || 0;
        const c = parseInt(certos.value, 10) || 0;
        certos.setCustomValidity(c > f ? "O número de acertos não pode ser maior que o de exercícios feitos." : "");
    };
    feitos.addEventListener("input", conferirAcertos);
    certos.addEventListener("input", conferirAcertos);

    // 4d. Estado "Salvando..." (só acontece se o navegador aprovar os campos).
    formRegistro.addEventListener("submit", () => {
        const botao = document.getElementById("botao-registrar");
        botao.disabled = true;          // evita registrar o mesmo estudo duas vezes
        botao.innerText = "Salvando...";
        document.getElementById("carregando").style.display = "block";
    });
}
