// ===== Motion da página inicial (teste) =====
// Tudo aqui é "melhoria progressiva": sem este arquivo a página funciona igual,
// só que parada. Quem ativou "reduzir movimento" no sistema também vê tudo parado.

(function () {
    const reduzir = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (reduzir || !("IntersectionObserver" in window)) {
        return; // nada de animação: o conteúdo já está visível no HTML
    }

    // Liga os estados iniciais do CSS (elementos escondidos esperando a vez)
    document.documentElement.classList.add("motion");

    // 1. Revela cada elemento quando ele entra na tela (uma vez só)
    const observador = new IntersectionObserver((entradas) => {
        entradas.forEach((entrada) => {
            if (!entrada.isIntersecting) return;
            const alvo = entrada.target;
            alvo.classList.add("visivel");
            contarNumeros(alvo);
            observador.unobserve(alvo);
        });
    }, { threshold: 0.18, rootMargin: "0px 0px -40px 0px" });

    document.querySelectorAll("[data-revelar], [data-titulo], [data-mock]").forEach((el) => {
        observador.observe(el);
    });

    // 2. Números que contam até o valor final (o valor certo já está no HTML)
    function contarNumeros(container) {
        const numeros = container.matches("[data-contar]")
            ? [container]
            : container.querySelectorAll("[data-contar]");
        numeros.forEach((el) => {
            if (el.dataset.contado) return;
            el.dataset.contado = "1";
            const fim = parseInt(el.dataset.contar, 10);
            const inicio = parseInt(el.dataset.contarDe || "0", 10);
            const duracao = 1100;
            const atraso = 350;
            const t0 = performance.now() + atraso;
            el.textContent = inicio;
            const passo = (agora) => {
                const p = Math.min(Math.max((agora - t0) / duracao, 0), 1);
                const suave = 1 - Math.pow(1 - p, 3); // desacelera no final
                el.textContent = Math.round(inicio + (fim - inicio) * suave);
                if (p < 1) requestAnimationFrame(passo);
            };
            requestAnimationFrame(passo);
        });
    }

    // 3. Brilho que segue o mouse + inclinação do painel (só com mouse, não no toque)
    const hero = document.querySelector("[data-holofote]");
    const mock = document.querySelector("[data-mock]");
    const temMouse = window.matchMedia("(hover: hover) and (pointer: fine)").matches;

    if (hero && temMouse) {
        let pendente = false;
        let ultimoEvento = null;

        hero.addEventListener("pointermove", (evento) => {
            ultimoEvento = evento;
            if (pendente) return;
            pendente = true;
            requestAnimationFrame(() => {
                pendente = false;
                const caixa = hero.getBoundingClientRect();
                const x = (ultimoEvento.clientX - caixa.left) / caixa.width;   // 0 a 1
                const y = (ultimoEvento.clientY - caixa.top) / caixa.height;   // 0 a 1
                hero.style.setProperty("--mx", (x * 100).toFixed(1) + "%");
                hero.style.setProperty("--my", (y * 100).toFixed(1) + "%");
                if (mock && mock.classList.contains("pronto")) {
                    mock.style.setProperty("--inclina-y", ((x - 0.5) * 8).toFixed(2) + "deg");
                    mock.style.setProperty("--inclina-x", ((0.5 - y) * 6).toFixed(2) + "deg");
                }
            });
        });

        hero.addEventListener("pointerleave", () => {
            if (!mock) return;
            mock.style.setProperty("--inclina-x", "0deg");
            mock.style.setProperty("--inclina-y", "0deg");
        });
    }

    // Depois da entrada do painel, a inclinação passa a responder rápido ao mouse
    if (mock) {
        mock.addEventListener("transitionend", (evento) => {
            if (evento.target === mock && evento.propertyName === "transform" && mock.classList.contains("visivel")) {
                mock.classList.add("pronto");
            }
        });
    }

    // 4. Menu ganha sombra ao rolar a página
    const menu = document.querySelector(".navbar");
    if (menu) {
        const sombra = () => menu.classList.toggle("com-sombra", window.scrollY > 8);
        window.addEventListener("scroll", sombra, { passive: true });
        sombra();
    }
})();
