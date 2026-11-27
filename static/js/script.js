// ===== JavaScript do StudyPlan =====
// O site funciona sem JavaScript; aqui só ficam melhorias de uso.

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

// 2. Estado "carregando" do formulário Registrar estudo.
// O evento "submit" só acontece se o navegador aprovar os campos (required, min, max).
const formRegistro = document.getElementById("form-registro");
if (formRegistro) {
    formRegistro.addEventListener("submit", () => {
        const botao = document.getElementById("botao-registrar");
        botao.disabled = true;          // evita registrar o mesmo estudo duas vezes
        botao.innerText = "Salvando...";
        document.getElementById("carregando").style.display = "block";
    });
}

// 3. Exercícios certos não pode passar de exercícios feitos (aviso na hora).
const campoFeitos = document.getElementById("exercicios");
const campoCertos = document.getElementById("acertos");
if (campoFeitos && campoCertos) {
    const conferir = () => {
        const feitos = parseInt(campoFeitos.value, 10);
        const certos = parseInt(campoCertos.value, 10);
        if (!isNaN(feitos) && !isNaN(certos) && certos > feitos) {
            campoCertos.setCustomValidity("Exercícios certos não pode ser maior que exercícios feitos.");
        } else {
            campoCertos.setCustomValidity("");
        }
    };
    campoFeitos.addEventListener("input", conferir);
    campoCertos.addEventListener("input", conferir);
}
