import datetime
from abc import ABC, abstractmethod


class ItemBibliotecario(ABC):

    def __init__(self, id_item):
        if not id_item or not str(id_item).strip():
            raise ValueError("O ID do item não pode ser vazio.")
        self.__id = str(id_item).strip()

    def get_id(self):
        return self.__id

    @abstractmethod
    def obter_descricao(self):
        pass

    @abstractmethod
    def pode_emprestar(self):
        pass


class Pessoa(ABC):

    def __init__(self, nome):
        if not nome or not str(nome).strip():
            raise ValueError("O nome não pode ser vazio.")
        self.__nome = str(nome).strip()

    def obter_nome(self):
        return self.__nome

    @property
    def nome(self):
        return self.__nome

    @nome.setter
    def nome(self, valor):
        if not valor or not str(valor).strip():
            raise ValueError("O nome não pode ser vazio.")
        self.__nome = str(valor).strip()

    def get_nome(self):
        return self.nome

    def set_nome(self, valor):
        self.nome = valor

    @abstractmethod
    def validar_identidade(self, credencial=None):
        pass


class Livro(ItemBibliotecario):

    def __init__(self, isbn, titulo, autor, data_aquisicao=None, id_item=None):
        identificador = id_item if id_item is not None else isbn
        super().__init__(identificador)

        self.__isbn = ""
        self.__titulo = ""
        self.__autor = ""

        self.isbn = isbn
        self.titulo = titulo
        self.autor = autor

        self._disponivel = True
        self.data_aquisicao = (
            data_aquisicao
            if data_aquisicao is not None
            else str(datetime.date.today())
        )

    @property
    def isbn(self):
        return self.__isbn

    @isbn.setter
    def isbn(self, valor):
        if not valor or not str(valor).strip():
            raise ValueError("O ISBN não pode ser vazio.")
        self.__isbn = str(valor).strip()

    @property
    def titulo(self):
        return self.__titulo

    @titulo.setter
    def titulo(self, valor):
        if not valor or not str(valor).strip():
            raise ValueError("O título não pode ser vazio.")
        self.__titulo = str(valor).strip()

    @property
    def autor(self):
        return self.__autor

    @autor.setter
    def autor(self, valor):
        if not valor or not str(valor).strip():
            raise ValueError("O autor não pode ser vazio.")
        self.__autor = str(valor).strip()

    @property
    def disponivel(self):
        return self._disponivel

    @disponivel.setter
    def disponivel(self, valor):
        if not isinstance(valor, bool):
            raise TypeError("A disponibilidade deve ser um valor booleano.")
        self._disponivel = valor

    @property
    def data_aquisicao(self):
        return self._data_aquisicao

    @data_aquisicao.setter
    def data_aquisicao(self, valor):
        if not valor or not str(valor).strip():
            raise ValueError("A data de aquisição não pode ser vazia.")
        self._data_aquisicao = str(valor).strip()

    def get_isbn(self):
        return self.isbn

    def set_isbn(self, valor):
        self.isbn = valor

    def get_titulo(self):
        return self.titulo

    def set_titulo(self, valor):
        self.titulo = valor

    def get_autor(self):
        return self.autor

    def set_autor(self, valor):
        self.autor = valor

    def get_disponivel(self):
        return self.disponivel

    def set_disponivel(self, valor):
        self.disponivel = valor

    def get_data_aquisicao(self):
        return self.data_aquisicao

    def set_data_aquisicao(self, valor):
        self.data_aquisicao = valor

    def obter_descricao(self):
        estado = "Disponível" if self._disponivel else "Emprestado"
        return f"Livro: '{self.__titulo}' | Autor: {self.__autor} | ISBN: {self.__isbn} | Aquisição: {self._data_aquisicao} | Estado: {estado}"

    def pode_emprestar(self):
        return self._disponivel

    def emprestar(self):
        if not self.pode_emprestar():
            return False
        self._disponivel = False
        return True

    def devolver(self):
        self._disponivel = True
        return True


class Membro(Pessoa):

    def __init__(
        self, nome, numero_membro, cartao_credito, multa_pendente=0.0
    ):
        super().__init__(nome)

        if not numero_membro or not str(numero_membro).strip():
            raise ValueError("O número de membro não pode ser vazio.")

        self.__numero_membro = str(numero_membro).strip()
        self.__cartao_credito = self._limpar_e_validar_cartao(cartao_credito)

        self._emprestimos_ativos = []
        if multa_pendente < 0:
            raise ValueError("A multa inicial não pode ser negativa.")
        self._multa_pendente = float(multa_pendente)

    def _limpar_e_validar_cartao(self, cartao):
        if not cartao:
            raise ValueError(
                "O cartão de crédito não pode ser nulo ou vazio."
            )
        cartao_limpo = str(cartao).replace(" ", "").replace("-", "")
        if not cartao_limpo.isdigit() or len(cartao_limpo) < 13:
            raise ValueError("Número de cartão de crédito inválido.")
        return cartao_limpo

    @property
    def numero_membro(self):
        return self.__numero_membro

    @numero_membro.setter
    def numero_membro(self, valor):
        if not valor or not str(valor).strip():
            raise ValueError("O número de membro não pode ser vazio.")
        self.__numero_membro = str(valor).strip()

    @property
    def cartao_credito(self):
        if len(self.__cartao_credito) >= 4:
            return f"****-****-****-{self.__cartao_credito[-4:]}"
        return "****"

    @property
    def emprestimos_ativos(self):
        return list(self._emprestimos_ativos)

    @property
    def multa_pendente(self):
        return self._multa_pendente

    @multa_pendente.setter
    def multa_pendente(self, valor):
        if valor < 0:
            raise ValueError("O valor da multa não pode ser negativo.")
        self._multa_pendente = float(valor)

    def get_numero_membro(self):
        return self.numero_membro

    def set_numero_membro(self, valor):
        self.numero_membro = valor

    def get_multa_pendente(self):
        return self.multa_pendente

    def set_multa_pendente(self, valor):
        self.multa_pendente = valor

    def get_emprestimos_ativos(self):
        return self.emprestimos_ativos

    def renovar_cartao(self, novo_cartao, codigo_seguranca=None):
        if self._multa_pendente > 0:
            raise PermissionError(
                "Não é permitido renovar o cartão com multas pendentes."
            )
        if codigo_seguranca is not None:
            codigo = str(codigo_seguranca).strip()
            if not codigo.isdigit() or len(codigo) not in (3, 4):
                raise ValueError("Código de segurança inválido.")
        self.__cartao_credito = self._limpar_e_validar_cartao(novo_cartao)
        return True

    def validar_identidade(self, credencial=None):
        if credencial is not None:
            return str(credencial).strip() == str(self.__numero_membro).strip()
        return bool(self.__numero_membro and str(self.__numero_membro).strip())

    def adicionar_emprestimo(self, item):
        if self._multa_pendente > 0:
            raise PermissionError(
                "Membro com multas pendentes não pode requisitar itens."
            )
        if not item.pode_emprestar():
            return False
        if item.emprestar():
            self._emprestimos_ativos.append(item)
            return True
        return False

    def devolver_item(self, item):
        if item in self._emprestimos_ativos:
            self._emprestimos_ativos.remove(item)
            item.devolver()
            return True
        return False

    def pagar_multa(self, valor):
        if valor <= 0:
            raise ValueError("O valor de pagamento deve ser positivo.")
        self._multa_pendente = max(0.0, self._multa_pendente - float(valor))


class Bibliotecario(Pessoa):

    def __init__(self, nome, numero_funcionario, senha):
        super().__init__(nome)

        if not numero_funcionario or not str(numero_funcionario).strip():
            raise ValueError("O número de funcionário não pode ser vazio.")
        if not senha or len(str(senha).strip()) < 4:
            raise ValueError("A senha deve ter pelo menos 4 caracteres.")

        self.__numero_funcionario = str(numero_funcionario).strip()
        self.__senha = str(senha).strip()

    def _verificar_credenciais(self, senha):
        return self.__senha == str(senha).strip()

    @property
    def numero_funcionario(self):
        return self.__numero_funcionario

    @numero_funcionario.setter
    def numero_funcionario(self, valor):
        if not valor or not str(valor).strip():
            raise ValueError("O número de funcionário não pode ser vazio.")
        self.__numero_funcionario = str(valor).strip()

    def get_numero_funcionario(self):
        return self.numero_funcionario

    def set_numero_funcionario(self, valor):
        self.numero_funcionario = valor

    def alterar_senha(self, senha_atual, nova_senha):
        if not self._verificar_credenciais(senha_atual):
            raise PermissionError("Acesso negado: senha atual incorreta.")
        if not nova_senha or len(str(nova_senha).strip()) < 4:
            raise ValueError("A nova senha deve ter pelo menos 4 caracteres.")
        self.__senha = str(nova_senha).strip()
        return True

    def aplicar_multa(self, membro, valor, senha):
        if not self._verificar_credenciais(senha):
            raise PermissionError("Acesso negado: credenciais inválidas.")
        if valor <= 0:
            raise ValueError("O valor da multa deve ser positivo.")
        membro.multa_pendente += float(valor)
        return True

    def abonar_multa(self, membro, senha):
        if not self._verificar_credenciais(senha):
            raise PermissionError("Acesso negado: credenciais inválidas.")
        membro.multa_pendente = 0.0
        return True

    def cadastrar_livro(self, isbn, titulo, autor, senha, data_aquisicao=None):
        if not self._verificar_credenciais(senha):
            raise PermissionError("Acesso negado: credenciais inválidas.")
        return Livro(isbn, titulo, autor, data_aquisicao)

    def validar_identidade(self, credencial=None):
        if credencial is not None:
            return self._verificar_credenciais(credencial)
        return bool(self.__numero_funcionario and self.__senha)


if __name__ == "__main__":
    try:
        item = ItemBibliotecario("ID-01")
    except TypeError:
        print("Classe abstrata ItemBibliotecario não pode ser instanciada diretamente.")

    try:
        pessoa = Pessoa("Ana")
    except TypeError:
        print("Classe abstrata Pessoa não pode ser instanciada diretamente.")

    livro = Livro("978-0132350884", "Clean Code", "Robert C. Martin", "2024-01-15")
    print(livro.obter_descricao())
    print("ID do Livro:", livro.get_id())
    print("Pode emprestar:", livro.pode_emprestar())

    try:
        livro.titulo = "   "
    except ValueError as e:
        print("Validação do título:", e)

    try:
        livro.disponivel = "sim"
    except TypeError as e:
        print("Validação da disponibilidade:", e)

    try:
        print(livro.__isbn)
    except AttributeError:
        print("Acesso direto a __isbn bloqueado por encapsulamento.")

    membro = Membro("Carlos Silva", "MEM-1001", "1234-5678-9012-3456")
    print("Nome do Membro:", membro.obter_nome())
    print("Identidade válida (MEM-1001):", membro.validar_identidade("MEM-1001"))
    print("Identidade válida (MEM-9999):", membro.validar_identidade("MEM-9999"))
    print("Cartão protegido:", membro.cartao_credito)

    try:
        print(membro.__cartao_credito)
    except AttributeError:
        print("Acesso direto a __cartao_credito bloqueado por encapsulamento.")

    membro.adicionar_emprestimo(livro)
    print("Livro emprestado. Pode emprestar novamente?", livro.pode_emprestar())
    print("Empréstimos ativos do membro:", len(membro.emprestimos_ativos))

    membro.multa_pendente = 15.50
    try:
        membro.renovar_cartao("9876-5432-1098-7654", "123")
    except PermissionError as e:
        print("Bloqueio de renovação de cartão:", e)

    membro.pagar_multa(15.50)
    membro.renovar_cartao("9876-5432-1098-7654", "123")
    print("Cartão renovado com sucesso:", membro.cartao_credito)

    membro.devolver_item(livro)
    print("Livro devolvido. Pode emprestar?", livro.pode_emprestar())

    bibliotecario = Bibliotecario("Dra. Beatriz", "FUNC-500", "admin123")
    print("Bibliotecário:", bibliotecario.obter_nome())
    print("Validação de identidade com senha correta:", bibliotecario.validar_identidade("admin123"))
    print("Validação de identidade com senha errada:", bibliotecario.validar_identidade("errada"))

    try:
        bibliotecario.aplicar_multa(membro, 5.0, "senha_incorreta")
    except PermissionError as e:
        print("Operação sensível bloqueada:", e)

    bibliotecario.aplicar_multa(membro, 5.0, "admin123")
    print("Multa aplicada pelo bibliotecário:", membro.multa_pendente)

    bibliotecario.abonar_multa(membro, "admin123")
    print("Multa após abono:", membro.multa_pendente)

    bibliotecario.alterar_senha("admin123", "novaSenha456")
    print("Nova validação com nova senha:", bibliotecario.validar_identidade("novaSenha456"))

    try:
        print(bibliotecario.__senha)
    except AttributeError:
        print("Acesso direto a __senha bloqueado por encapsulamento.")
