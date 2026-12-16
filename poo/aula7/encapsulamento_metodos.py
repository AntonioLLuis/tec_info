class Usuario:
    """Representa um usuário e protege sua senha e regras de validação."""

    def __init__(self, username, senha):
        self.username = username
        self.__senha = senha

    def __validar_forca_senha(self, senha):
        """Método privado: verifica se a senha atende aos critérios de segurança."""
        if len(senha) < 6:
            print("\nErro: A senha deve ter pelo menos 6 caracteres.")
            return False
        if " " in senha:
            print("\nErro: A senha não pode conter espaços.")
            return False
        return True

    def verificar_senha(self, senha_digitada):
        """Compara a senha digitada sem expor a senha real."""
        return self.__senha == senha_digitada

    def alterar_senha(self, senha_atual, nova_senha):
        """Permite trocar a senha mediante confirmação e validação interna."""
        if not self.verificar_senha(senha_atual):
            print("\nErro: Senha atual incorreta.")
            return False

        if not self.__validar_forca_senha(nova_senha):
            return False

        self.__senha = nova_senha
        print("\nSenha alterada com sucesso!")
        return True


class SistemaLogin:
    """Gerencia o cadastro, autenticação e sessão dos usuários."""

    def __init__(self):
        self.__usuarios = {}
        self.__usuario_logado = None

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

    def cadastrar(self, username, senha):
        if not self.__validar_cadastro(username, senha):
            return False

        self.__usuarios[username] = Usuario(username, senha)
        print(f"\nUsuário '{username}' cadastrado com sucesso!")
        return True

    def login(self, username, senha):
        usuario = self.__usuarios.get(username)
        if usuario and usuario.verificar_senha(senha):
            self.__usuario_logado = usuario
            print(f"\nBem-vindo(a), {usuario.username}! Login realizado.")
            return True
        print("\nUsuário ou senha incorretos.")
        return False

    def logout(self):
        if self.__usuario_logado:
            print(f"\nSessão encerrada. Até logo, {self.__usuario_logado.username}!")
            self.__usuario_logado = None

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
            self.__usuario_logado.alterar_senha(atual, nova)
        elif opcao == "2":
            self.logout()
        elif opcao == "0":
            return False
        else:
            print("\nOpção inválida.")
        return True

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
            return False
        else:
            print("\nOpção inválida.")
        return True

    def iniciar(self):
        """Método público: único ponto de entrada para iniciar o sistema."""
        rodando = True
        while rodando:
            print("\n" + "=" * 35)
            if self.__usuario_logado:
                rodando = self.__menu_logado()
            else:
                rodando = self.__menu_deslogado()


if __name__ == "__main__":
    sistema = SistemaLogin()
    sistema.iniciar()