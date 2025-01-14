

class User:
    def __init__(self, nome, email, senha, data_nascimento):
        self.nome = nome
        self.email = email
        self.senha = senha
        self.data_nascimento = data_nascimento

    def __str__(self):
        return f'nome:{self.nome}, emial: {self.email}'


class SistemaCadastro:
    def __init__(self):
        self.usuarios = []

    def adiconar_usuarios(self, nome, email, senha, data_nascimento):
        novo_usuario = User(nome, email, senha, data_nascimento)
        self.usuarios.append(novo_usuario)
        print(f'o {nome} e {email} foram adicionados com sucesso')

    def listar_usuarios(self):
        if not self.usuarios:
            return 'nenhum usuario encontrado'
        else:
            for i, usuario in enumerate(self.usuarios, start=1):
                print(f' {i}. {usuario} ')
            print()

    def remover_usuario(self, email):
        for usuario in self.usuarios:
            if usuario.email == email:
                self.usuarios.remove(usuario)
                print(f'usuario com email  {email} foi removido ')
            else:
                print(f'usuario com email {email} não encontrado')

    def buscar_Usuario(self, email):
        for usuario in self.usuarios:
            if usuario.email == email:
                return usuario
        return None

    def recuperar_conta(self, email, data_nascimento):
        usuario = self.buscar_Usuario(email)
        if usuario and usuario.data_nascimento == data_nascimento:
            print(f'conta recuperada com sucesso, sua conta usuario: {
                  usuario.email}, senha: {usuario.senha}')
        else:
            print('conta não encontrada')
            return

    def logar_usuario(self, email, senha):
        usuario = self.buscar_Usuario(email)
        if usuario and usuario.senha == senha:
            print(f'login {usuario} foi feito com sucesso')
        else:
            print('login ou senha estão errados')
            return


def menu():
    sistema = SistemaCadastro()

    while True:
        print()
        print('(: menu')
        print('1 - entrar')
        print('2 - cadastra')
        print('3 - recuperar conta')
        print('4 - listar usuarios')
        print('5 - sair')
        print()

        escolha = input('escolha uma das opções em cima: ')
        print()

        if escolha == '1':
            email = input('digite o email: ')
            senha = input('digite a senha: ')
            sistema.logar_usuario(email, senha)
        elif escolha == '2':
            nome = input('digite seu nome: ')
            email = input('digite o email: ')
            senha = input('digite a senha: ')
            data_nascimento = input('digite a data de nascimento: ')
            sistema.adiconar_usuarios(nome, email, senha, data_nascimento)
        elif escolha == '3':
            email = input('digite o email: ')
            data_nascimento = input('digite a data de nascimento: ')
            sistema.recuperar_conta(email, data_nascimento)
        elif escolha == '4':
            sistema.listar_usuarios()
        elif escolha == '5':
            print('Sistema fechando')
            break
        else:
            print('opção invalida')


if __name__ == "__main__":
    menu()
