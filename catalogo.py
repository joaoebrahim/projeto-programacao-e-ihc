"""
Catálogo de matérias do StudyPlan.

São sugestões para o aluno não precisar digitar: ele pode escolher uma
daqui ou cadastrar qualquer outro nome. Para incluir uma matéria nova,
basta acrescentar o nome na área certa (a lista é mostrada em ordem alfabética).
"""

import unicodedata


def _ordem(nome):
    """Chave de ordenação que ignora acentos e maiúsculas (Álgebra fica junto do A)."""
    sem_acento = unicodedata.normalize('NFKD', nome).encode('ascii', 'ignore').decode()
    return sem_acento.casefold()


CATALOGO = {
    "Exatas e Tecnologia": [
        "Álgebra Linear", "Algoritmos e Estruturas de Dados", "Análise e Projeto de Sistemas",
        "Arquitetura de Computadores", "Banco de Dados", "Cálculo I", "Cálculo II", "Cálculo III",
        "Cálculo Numérico", "Ciência de Dados", "Compiladores", "Computação Gráfica",
        "Desenvolvimento Mobile", "Desenvolvimento Web", "Engenharia de Software",
        "Equações Diferenciais", "Estatística", "Física I", "Física II", "Física III",
        "Geometria Analítica", "Inteligência Artificial", "Interação Humano-Computador",
        "Introdução à Programação", "Laboratório de Programação I", "Laboratório de Programação II",
        "Laboratório de Programação III", "Lógica de Programação", "Matemática Discreta",
        "Probabilidade e Estatística", "Programação Orientada a Objetos", "Redes de Computadores",
        "Segurança da Informação", "Sistemas Distribuídos", "Sistemas Operacionais",
        "Teoria da Computação", "Pesquisa Operacional", "Testes de Software",
        "Computação em Nuvem", "Governança de TI",
    ],
    "Engenharias": [
        "Desenho Técnico", "Eletricidade Aplicada", "Eletrônica Analógica", "Eletrônica Digital",
        "Fenômenos de Transporte", "Hidráulica", "Mecânica dos Fluidos", "Mecânica dos Solos",
        "Mecânica Geral", "Materiais de Construção", "Química Geral", "Resistência dos Materiais",
        "Termodinâmica", "Topografia", "Concreto Armado", "Estruturas de Aço",
        "Instalações Elétricas", "Gestão Ambiental",
    ],
    "Saúde": [
        "Anatomia Humana", "Biofísica", "Bioquímica", "Biologia Celular", "Embriologia",
        "Enfermagem em Saúde Coletiva", "Epidemiologia", "Farmacologia", "Fisiologia Humana",
        "Genética", "Histologia", "Imunologia", "Microbiologia", "Nutrição", "Parasitologia",
        "Patologia", "Psicologia do Desenvolvimento", "Saúde Pública", "Semiologia",
        "Bioestatística", "Psicopatologia", "Farmacotécnica", "Primeiros Socorros",
        "Fisioterapia Neurofuncional", "Odontologia Preventiva",
    ],
    "Negócios e Gestão": [
        "Administração Financeira", "Contabilidade Geral", "Contabilidade de Custos",
        "Direito Empresarial", "Economia", "Empreendedorismo", "Gestão de Pessoas",
        "Gestão de Projetos", "Gestão Pública", "Logística", "Marketing", "Matemática Financeira",
        "Teoria Geral da Administração", "Comportamento do Consumidor", "Estratégia Empresarial",
        "Finanças Pessoais", "Auditoria", "Comércio Exterior",
    ],
    "Direito": [
        "Direito Administrativo", "Direito Civil", "Direito Constitucional", "Direito do Consumidor",
        "Direito do Trabalho", "Direito Penal", "Direito Processual Civil", "Direito Processual Penal",
        "Direito Tributário", "Ética Profissional", "Filosofia do Direito", "Teoria Geral do Direito",
    ],
    "Humanas e Educação": [
        "Antropologia", "Didática", "Filosofia", "Metodologia Científica", "Psicologia",
        "Psicologia da Educação", "Sociologia", "Comunicação e Expressão",
        "História da Educação", "Ciência Política", "Jornalismo", "Publicidade e Propaganda", "Pedagogia Social",
    ],
    "Ensino Médio e ENEM": [
        "Artes", "Biologia", "Educação Física", "Física", "Geografia", "História",
        "Língua Portuguesa", "Literatura", "Matemática", "Química", "Redação",
        "Filosofia", "Sociologia", "Inglês", "Espanhol",
    ],
    "Concursos": [
        "Atualidades", "Direito Administrativo para Concursos", "Direito Constitucional para Concursos",
        "Informática para Concursos", "Legislação Específica", "Português para Concursos",
        "Raciocínio Lógico", "Matemática para Concursos", "Ética no Serviço Público",
        "Administração Pública", "Arquivologia",
    ],
    "Idiomas": [
        "Espanhol", "Francês", "Inglês", "Inglês Instrumental", "Libras",
    ],
}


def todas_as_materias():
    """Lista única e em ordem alfabética, usada no campo de busca (datalist)."""
    nomes = {nome for lista in CATALOGO.values() for nome in lista}
    return sorted(nomes, key=_ordem)


def areas_ordenadas():
    """Áreas com as matérias em ordem alfabética, para a seção 'Escolher por área'."""
    return {area: sorted(lista, key=_ordem) for area, lista in CATALOGO.items()}
