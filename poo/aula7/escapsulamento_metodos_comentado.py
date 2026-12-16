# ==============================================================================
# CLASSE 1: USUARIO
# ==============================================================================
# EXPLICAÇÃO: Define o "molde" (classe) que representa cada usuário do sistema.
# INTENÇÃO: Isolar os dados sensíveis do usuário (como a senha) e as regras
#           de segurança em um único lugar, evitando que o resto do programa
#           tenha acesso direto a essas informações.
class Usuario:
    """Representa um usuário e protege sua senha e regras de validação."""

    # EXPLICAÇÃO: Método construtor, executado automaticamente ao criar um novo Usuario.
    def __init__(self, username, senha):
        # EXPLICAÇÃO: Atributo público. Pode ser lido de fora (ex: usuario.username).
        self.username = username

        # EXPLICAÇÃO: ENCAPSULAMENTO DE ATRIBUTO (dois sublinhados '__' antes do nome).
        # INTENÇÃO: Trancar a senha dentro da classe (torná-la privada). Assim, ninguém
        #           de fora consegue fazer 'print(usuario.__senha)' ou alterá-la à força.
        self.__senha = senha

    # --------------------------------------------------------------------------
    # ENCAPSULAMENTO DE MÉTODO (1/4)
    # --------------------------------------------------------------------------
    # COMO FOI FEITO: Colocando dois sublinhados (__) antes do nome do método.
    # EXPLICAÇÃO: Método PRIVADO que verifica se uma senha tem 6+ caracteres e não tem espaços.
    # INTENÇÃO: Esta é uma regra interna ("a cozinha" da classe Usuario). Ninguém de fora
    #           precisa chamar '__validar_forca_senha()' diretamente. Apenas a própria
    #           classe usa este método para validar a troca de senha. Se um dia a regra
    #           mudar para 8 caracteres, alteramos só aqui e o resto do sistema continua intacto.
    def __validar_forca_senha(self, senha):
        """Método privado: verifica se a senha atende aos critérios de segurança."""
        if len(senha) < 6:
            print("\nErro: A senha deve ter pelo menos 6 caracteres.")
            return False
        if " " in senha:
            print("\nErro: A senha não pode conter espaços.")
            return False
        return True

    # EXPLICAÇÃO: Método PÚBLICO (sem '__'). Recebe uma tentativa de senha e compara com a real.
    # INTENÇÃO: Funcionar como o "botão do controle remoto". O sistema de login pergunta
    #           ao usuário "essa senha bate?" e recebe apenas True ou False, sem nunca
    #           descobrir qual é a senha verdadeira guardada em 'self.__senha'.
    def verificar_senha(self, senha_digitada):
        """Compara a senha digitada sem expor a senha real."""
        return self.__senha == senha_digitada

    # EXPLICAÇÃO: Método PÚBLICO para trocar a senha de forma segura.
    # INTENÇÃO: Garantir que a senha só mude se passar por DUAS barreiras:
    #           1) Confirmar que o usuário sabe a senha atual;
    #           2) Passar pela validação interna do método privado '__validar_forca_senha'.
    def alterar_senha(self, senha_atual, nova_senha):
        """Permite trocar a senha mediante confirmação e validação interna."""
        if not self.verificar_senha(senha_atual):
            print("\nErro: Senha atual incorreta.")
            return False

        # EXPLICAÇÃO: Chamada interna ao método privado usando 'self'.
        # INTENÇÃO: Como estamos DENTRO da classe Usuario, temos permissão para
        #           acessar a "cozinha" (método privado) e validar a nova senha.
        if not self.__validar_forca_senha(nova_senha):
            return False

        # Se passou nas duas validações, atualiza o atributo privado com segurança.
        self.__senha = nova_senha
        print("\nSenha alterada com sucesso!")
        return True


# ==============================================================================
# CLASSE 2: SISTEMA DE LOGIN
# ==============================================================================
# EXPLICAÇÃO: Classe responsável por gerenciar todos os usuários, sessões e menus.
# INTENÇÃO: Separar responsabilidades. A classe 'Usuario' cuida dos dados de uma pessoa;
#           a classe 'SistemaLogin' orquestra o funcionamento geral do programa.
class SistemaLogin:
    """Gerencia o cadastro, autenticação e sessão dos usuários."""

    def __init__(self):
        # EXPLICAÇÃO: Atributos PRIVADOS ('__') que guardam o "banco de dados" e a sessão ativa.
        # INTENÇÃO: Impedir que o código externo apague a lista de usuários ou force um login
        #           fazendo 'sistema.__usuario_logado = ...' sem passar pela verificação de senha.
        self.__usuarios = {}          # Dicionário no formato: {"nome": objeto_Usuario}
        self.__usuario_logado = None  # Começa vazio (None), indicando ninguém logado.

    # --------------------------------------------------------------------------
    # ENCAPSULAMENTO DE MÉTODO (2/4)
    # --------------------------------------------------------------------------
    # COMO FOI FEITO: Prefixo '__' no nome do método ('__validar_cadastro').
    # EXPLICAÇÃO: Método PRIVADO que concentra todas as verificações antes de criar uma conta.
    # INTENÇÃO: Deixar o método público 'cadastrar()' limpo e fácil de ler. Quem usa o
    #           sistema não precisa chamar a validação manualmente; ela acontece de forma
    #           automática e escondida sempre que alguém tenta se cadastrar.
    def __validar_cadastro(self, username, senha):
        """Método privado: valida se os dados de cadastro são permitidos."""
        if username in self.__usuarios:
            print(f"\nErro: O usuário '{username}' já existe.")
            return False
        if not username or not senha:
            print("\nErro: Usuário e senha não podem ficar vazios.")
            return False
        if len(senha) < 6 or " " in senha:
            print("\nErro: A senha deve ter no mínimo 6 caracteres e sem espaços.")
            return False
        return True

    # EXPLICAÇÃO: Método PÚBLICO para registrar um novo usuário.
    # INTENÇÃO: Delegar a checagem de erros para o método privado '__validar_cadastro'.
    #           Se tudo estiver certo, instancia o objeto 'Usuario' e salva no dicionário.
    def cadastrar(self, username, senha):
        if not self.__validar_cadastro(username, senha):
            return False

        self.__usuarios[username] = Usuario(username, senha)
        print(f"\nUsuário '{username}' cadastrado com sucesso!")
        return True

    # EXPLICAÇÃO: Método PÚBLICO que autentica o usuário.
    # INTENÇÃO: Buscar o usuário de forma segura com '.get()' (que retorna None em vez de
    #           quebrar o programa se o nome não existir) e pedir ao próprio objeto Usuario
    #           para validar a senha.
    def login(self, username, senha):
        usuario = self.__usuarios.get(username)
        if usuario and usuario.verificar_senha(senha):
            self.__usuario_logado = usuario
            print(f"\nBem-vindo(a), {usuario.username}! Login realizado.")
            return True
        print("\nUsuário ou senha incorretos.")
        return False

    # EXPLICAÇÃO: Método PÚBLICO que encerra a sessão atual.
    # INTENÇÃO: Voltar 'self.__usuario_logado' para None de forma controlada e avisar o usuário.
    def logout(self):
        if self.__usuario_logado:
            print(f"\nSessão encerrada. Até logo, {self.__usuario_logado.username}!")
            self.__usuario_logado = None

    # --------------------------------------------------------------------------
    # ENCAPSULAMENTO DE MÉTODO (3/4)
    # --------------------------------------------------------------------------
    # COMO FOI FEITO: Prefixo '__' no nome do método ('__menu_logado').
    # EXPLICAÇÃO: Método PRIVADO que exibe e processa as opções apenas de quem JÁ está logado.
    # INTENÇÃO: Segurança e organização! Se esse método fosse público, alguém poderia chamá-lo
    #           fora de hora (quando '__usuario_logado' ainda é None), o que causaria um erro
    #           grave no programa. Sendo privado, só o método 'iniciar()' pode abri-lo após
    #           confirmar que existe um usuário autenticado.
    def __menu_logado(self):
        """Método privado: exibe e controla as opções de quem está logado."""
        print(f"LOGADO COMO: {self.__usuario_logado.username}".center(35))
        print("=" * 35)
        print("1 - Alterar senha")
        print("2 - Sair da conta (Logout)")
        print("0 - Encerrar programa")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            atual = input("Digite a senha atual: ")
            nova = input("Digite a nova senha: ")
            # Delega a troca de senha para o próprio objeto Usuario logado
            self.__usuario_logado.alterar_senha(atual, nova)
        elif opcao == "2":
            self.logout()
        elif opcao == "0":
            return False  # Retorna False para avisar o loop em 'iniciar()' que deve parar
        else:
            print("\nOpção inválida.")
        return True       # Retorna True para manter o programa rodando

    # --------------------------------------------------------------------------
    # ENCAPSULAMENTO DE MÉTODO (4/4)
    # --------------------------------------------------------------------------
    # COMO FOI FEITO: Prefixo '__' no nome do método ('__menu_deslogado').
    # EXPLICAÇÃO: Método PRIVADO que exibe e processa as opções da tela inicial.
    # INTENÇÃO: Dividir a interface em blocos menores e organizados. Evita que o método
    #           'iniciar()' fique gigante e esconde o controle interno das telas de quem
    #           está apenas executando o sistema.
    def __menu_deslogado(self):
        """Método privado: exibe e controla as opções da tela inicial."""
        print("SISTEMA DE LOGIN".center(35))
        print("=" * 35)
        print("1 - Cadastrar novo usuário")
        print("2 - Fazer login")
        print("0 - Encerrar programa")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            user = input("Novo usuário: ").strip()
            pwd = input("Senha (mín. 6 caracteres): ").strip()
            self.cadastrar(user, pwd)
        elif opcao == "2":
            user = input("Usuário: ").strip()
            pwd = input("Senha: ").strip()
            self.login(user, pwd)
        elif opcao == "0":
            return False  # Avisa o loop principal para encerrar
        else:
            print("\nOpção inválida.")
        return True       # Mantém o loop principal rodando

    # EXPLICAÇÃO: Método PÚBLICO principal que mantém o programa em execução.
    # INTENÇÃO: Ser o "botão de ligar" do sistema. Repare como ficou curto e limpo:
    #           ele apenas decide qual menu privado exibir com base no estado da sessão.
    def iniciar(self):
        """Método público: único ponto de entrada para iniciar o sistema."""
        rodando = True
        while rodando:
            print("\n" + "=" * 35)
            # Se houver alguém logado, chama o menu privado de logado; senão, o de deslogado.
            if self.__usuario_logado:
                rodando = self.__menu_logado()
            else:
                rodando = self.__menu_deslogado()


# ==============================================================================
# FLUXO PRINCIPAL (EXECUÇÃO DO PROGRAMA)
# ==============================================================================
# EXPLICAÇÃO: Garante que o código abaixo só rode quando este arquivo for executado
#             diretamente (e não quando for importado por outro arquivo Python).
if __name__ == "__main__":
    # EXPLICAÇÃO: Instancia (cria) o objeto 'sistema' a partir da classe 'SistemaLogin'.
    sistema = SistemaLogin()

    # EXPLICAÇÃO: Chama o único método público necessário para operar a interface.
    # INTENÇÃO: Mostrar a beleza do encapsulamento na prática: o fluxo principal tem
    #           apenas 2 linhas! Toda a complexidade de senhas, validações e menus está
    #           protegida e organizada dentro das classes.
    sistema.iniciar()