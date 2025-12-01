from enum import Enum
from typing import List

class TipoUsuario(Enum):
    ALUNO = "Aluno"
    MODERADOR = "Moderador" 
    ADMINISTRADOR = "Administrador"

class StatusCurso(Enum):
    RASCUNHO = "Rascunho"
    AGUARDANDO_APROVACAO = "Aguardando_aprovacao"
    APROVADO = "Aprovado"
    PUBLICADO = "Publicado"
    ARQUIVADO = "Arquivado"

class StatusInscricao(Enum):
    ATIVA = "Ativa"
    CONCLUIDA = "Concluida"

class StatusProgresso(Enum):
    NAO_INICIADO = "Nao_iniciado"
    EM_ANDAMENTO = "Em_andamento" 
    CONCLUIDO = "Concluido"

class StatusSolicitacao(Enum):
    PENDENTE = "Pendente"
    APROVADA = "Aprovada"
    REJEITADA = "Rejeitada"

class Dificuldade(Enum):
    FACIL = "Facil"
    INTERMEDIARIO = "Intermediario"
    DIFICIL = "Dificil"

class TipoMaterial(Enum):
    TEXTO = "Texto"
    VIDEO = "Video"
    IMAGEM = "Imagem"

class Usuario:
    def __init__(self, id: int, nome: str, email: str, senha: str, tipo: TipoUsuario):
        self.id = id
        self.nome = nome
        self.email = email
        self.senha = senha
        self.tipo = tipo
        self.inscricoes: List['Inscricao'] = []

    def autenticar(self, email: str, senha: str) -> bool: 
        return self.email == email and self.senha == senha
    
    def adicionar_inscricao(self, inscricao):
        self.inscricoes.append(inscricao)



class Curso:
    def __init__(self, id: int, nome: str, descricao: str, duracao: str, 
                 dificuldade: Dificuldade, notaMinima: int, status: StatusCurso, autor: Usuario):
        self.id = id
        self.nome = nome
        self.descricao = descricao
        self.duracao = duracao
        self.dificuldade = dificuldade
        self.notaMinima = notaMinima
        self.status = status
        self.autor = autor
        self.modulos: List['Modulo'] = []
        self.inscricoes: List['Inscricao'] = []

    def submeter_aprovacao(self):
        if self.status == StatusCurso.RASCUNHO:
            self.status = StatusCurso.AGUARDANDO_APROVACAO
    
    def esta_publicado(self):
        return self.status == StatusCurso.PUBLICADO

    def adicionar_modulo(self, modulo):
        self.modulos.append(modulo)

    def aprovar_curso(self):
        if self.status == StatusCurso.AGUARDANDO_APROVACAO:
            self.status = StatusCurso.APROVADO

    def reprovar_curso(self):
        if self.status == StatusCurso.AGUARDANDO_APROVACAO:
            self.status = StatusCurso.RASCUNHO

    def publicar_curso(self):
        if self.status == StatusCurso.APROVADO:
            self.status = StatusCurso.PUBLICADO

class Inscricao:
    def __init__(
            self, id: int, status: StatusInscricao, aluno: Usuario, curso: Curso, 
             dataInicio: str, progresso: StatusProgresso
        ):
        self.id = id
        self.status = status
        self.aluno = aluno
        self.curso = curso
        self.dataInicio = dataInicio
        self.progresso = progresso
        self.percentual_concluido = 0.0
        self.nota_final = 0.0

    def atualizar_progresso(self, percentual):
        self.percentual_concluido = percentual
        if percentual == 0:
            self.progresso = StatusProgresso.NAO_INICIADO
        elif percentual < 100:
            self.progresso = StatusProgresso.EM_ANDAMENTO
        else:
            self.progresso = StatusProgresso.CONCLUIDO
        
    def definir_nota_final(self, nota):
        self.nota_final = nota

    def pode_solicitar_certificado(self):
        return (self.percentual_concluido >= 75.0 
                and self.nota_final >= self.curso.notaMinima
                and self.progresso == StatusProgresso.CONCLUIDO
                )




class Modulo:
    def __init__(self, id: int, nome: str, descricacao: str = ""):
        self.id = id
        self.nome = nome
        self.descricacao = descricacao
        self.materiais: List['Material'] = []
        self.prova: 'Prova' = None

    def adicionar_material(self, material):
        self.materiais.append(material)

class Material:
    def __init__(self, id: int, tipo: TipoMaterial, url: str):
        self.id = id
        self.tipo = tipo
        self.url = url

class Prova:
    def __init__(self, id: int):
        self.id = id
        self.questoes: List['Questao'] = []

    def adicionar_questao(self, questao):
        self.questoes.append(questao)

    def calcular_nota(self, respostas):
        """ Calcula a nota baseada nas questões corretas"""
        acertos = 0
        for i, questao in enumerate(self.questoes):
            if i < len(respostas) and respostas[i] in questao.alternativas:
                if respostas[i].correta:
                    acertos += 1
        return (acertos / len(self.questoes) * 100) if self.questoes else 0



class Questao:
    def __init__(self, id: int, enunciado: str):
        self.id = id
        self.enunciado = enunciado
        self.alternativas: List['Alternativa'] = []

    def adicionar_alternativa(self, alternativa):
        self.alternativas.append(alternativa)

class Alternativa:
    def __init__(self, id: int, texto: str, correta: bool):
        self.id = id
        self.texto = texto
        self.correta = correta

class Solicitacao:
    def __init__(self, id: int, usuario: Usuario, motivo: str, status: StatusSolicitacao, dataEnvio: str):
        self.id = id
        self.usuario = usuario
        self.motivo = motivo
        self.status = status
        self.dataEnvio = dataEnvio
        self.dataResposta = None 
