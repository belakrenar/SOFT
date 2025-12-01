from modelos import *
import unittest

class TestCriacaoUsuario(unittest.TestCase):
    print(">>> Executando testes unitários de criação de usuário")

    def setUp(self):
        self.email = "joao@email.com"
        self.usuario = Usuario(1, "João Klein", self.email, "senha123", TipoUsuario.ALUNO)
        self.moderador = Usuario(2, "João Klein", self.email, "senha123", TipoUsuario.MODERADOR)
        self.administrador = Usuario(3, "João Klein", self.email, "senha123", TipoUsuario.ADMINISTRADOR)
        self.pessoa = None

    def test_criacao_usuario(self):
        self.pessoa = self.usuario
        self.assertEqual(self.pessoa.id, 1)
        self.assertEqual(self.pessoa.tipo, TipoUsuario.ALUNO)
    
    def test_criacao_moderador(self):
        self.pessoa = self.moderador
        self.assertEqual(self.pessoa.id, 2)
        self.assertEqual(self.pessoa.tipo, TipoUsuario.MODERADOR)
    
    def test_criacao_administrador(self):
        self.pessoa = self.administrador 
        self.assertEqual(self.pessoa.id, 3)
        self.assertEqual(self.pessoa.tipo, TipoUsuario.ADMINISTRADOR)

    def test_email_valido(self):
        """ 
            Usa ER para encontrar email
            ^ A partir do início da string
            [^@]+ qualquer coisa uma ou mais vezes EXCETO @
            Seguido exatamente de UM @
            [^@]+ Seguido por qualquer coisa uma ou mais vezes exceto @
            \\. Seguido exatamente por um ponto literal
            [^@]+ Seguido por qualquer coisa uma ou mais vezes EXCETO @
            $ Término da String
        """
        padrao = r"^[^@]+@[^@]+\.[^@]+$" 
        self.assertRegex(self.usuario.email, padrao)

class TestLoginAutenticacao(unittest.TestCase):
    print(">>> Executando testes unitários de login e autenticação")

    def setUp(self):
        self.usuario = Usuario(1, "João Klein", "joao@email.com", "senha123", TipoUsuario.ALUNO)

    def test_autenticacao_sucesso(self):
        """Testa autenticação bem-sucedida com credenciais corretas"""
        self.assertTrue(self.usuario.autenticar("joao@email.com", "senha123"))
    
    def test_autenticacao_email_incorreto(self):
        """Testa falha na autenticação com email incorreto"""
        self.assertFalse(self.usuario.autenticar("email_errado@email.com", "senha123"))
    
    def test_autenticacao_senha_incorreta(self):
        """Testa falha na autenticação com senha incorreta"""
        self.assertFalse(self.usuario.autenticar("joao@email.com", "senha_errada"))
    
    def test_autenticacao_credenciais_vazias(self):
        """Testa autenticação com credenciais vazias"""
        self.assertFalse(self.usuario.autenticar("", ""))
        self.assertFalse(self.usuario.autenticar("joao@email.com", ""))
        self.assertFalse(self.usuario.autenticar("", "senha123"))


class TestCriacaoCurso(unittest.TestCase):
    print(">>> Executando testes unitários de criação de curso")

    def setUp(self):
        self.moderador = Usuario(2, "Maria Silva", "maria@email.com", "senha456", TipoUsuario.MODERADOR)
        self.curso = Curso(1, "Python Básico", "Curso introdutório", "40h", 
                          Dificuldade.FACIL, 70, StatusCurso.RASCUNHO, self.moderador)

    def test_criacao_curso_rascunho(self):
        """Testa criação de curso com status Rascunho por moderador"""
        self.assertEqual(self.curso.status, StatusCurso.RASCUNHO)
        self.assertEqual(self.curso.autor.tipo, TipoUsuario.MODERADOR)
        self.assertEqual(self.curso.nome, "Python Básico")
    
    def test_submeter_curso_aprovacao(self):
        """Testa submissão de curso para aprovação"""
        self.curso.submeter_aprovacao()
        self.assertEqual(self.curso.status, StatusCurso.AGUARDANDO_APROVACAO)


class TestPlataformaOnline(unittest.TestCase):
    """Classe principal que para agrupar todos os testes"""
    
    def test_plataforma_inicializacao(self):
        print(">>> Executando teste de inicialização da plataforma")
        self.assertTrue(True)  # Teste básico de inicialização

class TestInscricaoCurso(unittest.TestCase):
    print(">>> Executando testes unitários de inscrição em curso")

    def setUp(self):
        self.aluno = Usuario(1, "João Aluno", "joao@email.com", "senha123", TipoUsuario.ALUNO)
        self.moderador = Usuario(2, "Maria Helena", "maria@email.com", "senha456", TipoUsuario.MODERADOR)
        self.curso_publicado = Curso(1, "Python Avançado", "Curso avançado", "60h", 
                                   Dificuldade.DIFICIL, 80, StatusCurso.PUBLICADO, self.moderador)

    def test_inscricao_curso_publicado(self):
        """Testa inscrição de aluno em curso publicado"""
        inscricao = Inscricao(1, StatusInscricao.ATIVA, self.aluno, self.curso_publicado, 
                             "2024-01-01", StatusProgresso.NAO_INICIADO)
        
        self.aluno.adicionar_inscricao(inscricao)
        self.curso_publicado.inscricoes.append(inscricao)
        
        self.assertEqual(len(self.aluno.inscricoes), 1)
        self.assertEqual(self.aluno.inscricoes[0].curso.nome, "Python Avançado")
        self.assertEqual(self.aluno.inscricoes[0].status, StatusInscricao.ATIVA)

    def test_curso_publicado_valido(self):
        """Testa se curso está disponível para inscrição"""
        self.assertTrue(self.curso_publicado.esta_publicado())


class TestAdicaoModuloMateriais(unittest.TestCase):
    print(">>> Executando testes unitários de adição de módulo e materiais")

    def setUp(self):
        self.moderador = Usuario(2, "Maria R.", "maria@email.com", "senha456", TipoUsuario.MODERADOR)
        self.curso = Curso(1, "Python Básico", "Curso introdutório", "40h", 
                          Dificuldade.FACIL, 70, StatusCurso.RASCUNHO, self.moderador)
        self.modulo = Modulo(1, "Introdução ao Python", "Conceitos básicos")
        self.material_video = Material(1, TipoMaterial.VIDEO, "https://youtube.com/video_aula1") 
        self.material_texto = Material(2, TipoMaterial.TEXTO, "https://drive.com/apostila1")

    def test_adicionar_modulo_curso(self):
        """Testa adição de módulo a um curso"""
        self.curso.adicionar_modulo(self.modulo)
        self.assertEqual(len(self.curso.modulos), 1)
        self.assertEqual(self.curso.modulos[0].nome, "Introdução ao Python")

    def test_adicionar_materiais_modulo(self):
        """Testa adição de diferentes tipos de material a um módulo"""
        self.modulo.adicionar_material(self.material_video)
        self.modulo.adicionar_material(self.material_texto)
        
        self.assertEqual(len(self.modulo.materiais), 2)
        self.assertEqual(self.modulo.materiais[0].tipo, TipoMaterial.VIDEO)
        self.assertEqual(self.modulo.materiais[1].tipo, TipoMaterial.TEXTO)

    def test_url_material_video_valida(self):
        """Testa se URL de vídeo é válida"""
        self.assertTrue(self.material_video.url.startswith(('https://youtube.com/', 'https://vimeo.com/')))

class TestCriacaoRealizacaoProva(unittest.TestCase):
    print(">>> Executando testes unitários de criação e realização de prova")

    def setUp(self):
        self.prova = Prova(1)
        self.questao = Questao(1, "Qual é a saída do print(2 + 2)?")
        self.alternativa_correta = Alternativa(1, "4", True)
        self.alternativa_incorreta = Alternativa(2, "22", False)

    def test_criacao_prova_com_questoes(self):
        """Testa criação de prova com questões e alternativas"""
        self.questao.adicionar_alternativa(self.alternativa_correta)
        self.questao.adicionar_alternativa(self.alternativa_incorreta)
        self.prova.adicionar_questao(self.questao)
        
        self.assertEqual(len(self.prova.questoes), 1)
        self.assertEqual(len(self.prova.questoes[0].alternativas), 2)
        self.assertTrue(any(alt.correta for alt in self.prova.questoes[0].alternativas))

    def test_calculo_nota_prova(self):
        """Testa cálculo de nota baseado nas respostas corretas"""
        self.questao.adicionar_alternativa(self.alternativa_correta)
        self.questao.adicionar_alternativa(self.alternativa_incorreta)
        self.prova.adicionar_questao(self.questao)
        
        # Simula resposta correta
        respostas = [self.alternativa_correta]
        nota = self.prova.calcular_nota(respostas)
        
        self.assertEqual(nota, 100.0)


class TestProgressoAluno(unittest.TestCase):
    print(">>> Executando testes unitários de progresso do aluno")

    def setUp(self):
        self.aluno = Usuario(1, "João Aluno", "joao@email.com", "senha123", TipoUsuario.ALUNO)
        self.moderador = Usuario(2, "Maria Moderador", "maria@email.com", "senha456", TipoUsuario.MODERADOR)
        self.curso = Curso(1, "Python Básico", "Curso introdutório", "40h", 
                          Dificuldade.FACIL, 70, StatusCurso.PUBLICADO, self.moderador)
        self.inscricao = Inscricao(1, StatusInscricao.ATIVA, self.aluno, self.curso, 
                                  "2024-01-01", StatusProgresso.NAO_INICIADO)

    def test_atualizacao_progresso(self):
        """Testa atualização do progresso do aluno"""
        self.inscricao.atualizar_progresso(50.0)
        
        self.assertEqual(self.inscricao.percentual_concluido, 50.0)
        self.assertEqual(self.inscricao.progresso, StatusProgresso.EM_ANDAMENTO)

    def test_conclusao_curso(self):
        """Testa marcação de curso como concluído"""
        self.inscricao.atualizar_progresso(100.0)
        self.inscricao.definir_nota_final(85.0)
        
        self.assertEqual(self.inscricao.progresso, StatusProgresso.CONCLUIDO)
        self.assertEqual(self.inscricao.status, StatusInscricao.ATIVA)
        self.assertEqual(self.inscricao.nota_final, 85.0)

class TestSolicitacaoCertificado(unittest.TestCase):
    print(">>> Executando testes unitários de solicitação de certificado")

    def setUp(self):
        self.aluno = Usuario(1, "João Aluno", "joao@email.com", "senha123", TipoUsuario.ALUNO)
        self.moderador = Usuario(2, "Maria Moderador", "maria@email.com", "senha456", TipoUsuario.MODERADOR)
        self.curso = Curso(1, "Python Básico", "Curso introdutório", "40h", 
                          Dificuldade.FACIL, 70, StatusCurso.PUBLICADO, self.moderador)
        self.inscricao = Inscricao(1, StatusInscricao.ATIVA, self.aluno, self.curso, 
                                  "2024-01-01", StatusProgresso.CONCLUIDO)

    def test_pode_solicitar_certificado_aprovado(self):
        """Testa se aluno pode solicitar certificado com progresso e nota suficientes"""
        self.inscricao.atualizar_progresso(100.0)
        self.inscricao.definir_nota_final(85.0)
        
        self.assertTrue(self.inscricao.pode_solicitar_certificado())

    def test_nao_pode_solicitar_certificado_insuficiente(self):
        """Testa se aluno não pode solicitar certificado com progresso insuficiente"""
        self.inscricao.atualizar_progresso(70.0)
        self.inscricao.definir_nota_final(85.0)
        
        self.assertFalse(self.inscricao.pode_solicitar_certificado())

    def test_nao_pode_solicitar_certificado_nota_baixa(self):
        """Testa se aluno não pode solicitar certificado com nota abaixo do mínimo"""
        self.inscricao.atualizar_progresso(100.0)
        self.inscricao.definir_nota_final(65.0)  # Nota mínima é 70
        
        self.assertFalse(self.inscricao.pode_solicitar_certificado())


class TestAprovacaoCursoAdmin(unittest.TestCase):
    print(">>> Executando testes unitários de aprovação de curso")

    def setUp(self):
        self.admin = Usuario(1, "Admin", "admin@email.com", "senha123", TipoUsuario.ADMINISTRADOR)
        self.moderador = Usuario(2, "Maria Moderador", "maria@email.com", "senha456", TipoUsuario.MODERADOR)
        self.curso_aguardando = Curso(1, "Python Avançado", "Curso avançado", "60h", 
                                     Dificuldade.DIFICIL, 80, StatusCurso.AGUARDANDO_APROVACAO, self.moderador)

    def test_aprovacao_curso(self):
        """Testa aprovação de curso por administrador"""
        self.curso_aguardando.aprovar_curso()
        self.assertEqual(self.curso_aguardando.status, StatusCurso.APROVADO)

    def test_reprovacao_curso(self):
        """Testa reprovação de curso por administrador"""
        self.curso_aguardando.reprovar_curso()
        self.assertEqual(self.curso_aguardando.status, StatusCurso.RASCUNHO)

    def test_publicacao_curso_aprovado(self):
        """Testa publicação de curso aprovado"""
        self.curso_aguardando.aprovar_curso()
        self.curso_aguardando.publicar_curso()
        self.assertEqual(self.curso_aguardando.status, StatusCurso.PUBLICADO)

    def test_nao_publicar_curso_nao_aprovado(self):
        """Testa que curso não aprovado não pode ser publicado"""
        self.curso_aguardando.publicar_curso()  # Tenta publicar sem aprovar
        self.assertEqual(self.curso_aguardando.status, StatusCurso.AGUARDANDO_APROVACAO)

if __name__ == '__main__':
    unittest.main()