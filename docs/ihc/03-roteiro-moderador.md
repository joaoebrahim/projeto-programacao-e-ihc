# 3. Roteiro do moderador

Ler **igual para todos** os participantes. Não ajudar durante as tarefas.

## Antes de cada sessão (checklist)

- [ ] Servidor parado → apagar `studyplan.db` → `flask --app main run --debug`
- [ ] Navegador em janela anônima, aberto em `http://127.0.0.1:5000`
- [ ] Cronômetro do celular zerado
- [ ] Ficha do participante (`06-registro-das-sessoes.md`) aberta ou impressa
- [ ] Termo de consentimento e questionário SUS em mãos

## 1. Boas-vindas (2 min)

> "Obrigado por ajudar! Eu fiz um site para a faculdade e quero ver se ele é fácil de usar. **Quem está sendo testado é o site, não você.** Se algo der errado, é culpa do site, e isso me ajuda a melhorar.
>
> Vou te pedir algumas tarefas. Enquanto faz, **tente falar em voz alta o que está pensando**: o que está procurando, o que achou estranho, o que esperava que acontecesse.
>
> Eu não vou poder te ajudar durante as tarefas, porque quero ver como seria se você estivesse sozinho(a). Se travar, pode me dizer 'desisto' e a gente passa para a próxima. Tudo bem?"

Entregar o **termo de consentimento** para assinar.

## 2. Aquecimento (2 min)

1. "Você costuma usar o computador ou o celular para quê?"
2. "Já usou algum site ou aplicativo para organizar estudos, tarefas ou agenda?"
3. "Quando estudava para provas, como sabia o que precisava revisar?"

## 3. Tarefas (10 min)

Ler cada cenário, iniciar o cronômetro, observar. Ao final de cada tarefa perguntar:
> "De 1 a 7, sendo 1 muito difícil e 7 muito fácil, como foi essa tarefa?"

| # | Ler para o participante |
|---|-------------------------|
| T1 | "Você ouviu falar de um site para organizar os estudos. **Crie uma conta para você.** Pode usar um e-mail inventado, como `seunome@teste.com`." |
| T2 | "Agora **entre na sua conta**." |
| T3 | "Você tem prova de **Matemática** no dia **15 de dezembro de 2026**. **Coloque essa matéria no site.**" |
| T4 | "Ontem você estudou **Frações** por **45 minutos**. Fez **10 exercícios** e acertou **6**. **Registre esse estudo.**" |
| T5 | "Olhando o site, **me diga: qual matéria você precisa revisar? E quando é a sua próxima prova?**" |
| T6 | "Terminou por hoje. **Saia da sua conta.**" |

**Regras do moderador:**
- Se perguntarem "onde eu clico?": responder "Onde você acha que seria?".
- Se ficar **mais de 3 minutos** travado na mesma tarefa: anotar "Não concluída", ajudar só o mínimo para seguir e marcar "Com ajuda".
- Anotar falas **com as palavras da pessoa**, entre aspas.
- Anotar cada clique fora do caminho ideal e cada mensagem de erro que aparecer.

## 4. Questionário SUS (3 min)

Entregar `05-questionario-sus.md` e pedir para marcar sem pensar muito.

## 5. Perguntas finais (3 min)

1. "O que você achou mais fácil?"
2. "O que foi mais difícil ou confuso?"
3. "O que quer dizer o selo **Revisar** que apareceu na matéria?"
4. "Se pudesse mudar uma coisa no site, o que seria?"
5. "Você usaria esse site para estudar? Por quê?"

## 6. Encerramento

> "Muito obrigado! Isso vai me ajudar muito a melhorar o site."

Logo depois (enquanto lembra): completar a ficha e calcular o SUS com
`python docs/ihc/calcular_sus.py <10 respostas>`.
