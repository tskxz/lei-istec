class Book:


    def __init__(self, isbn: str, title: str, author: str, total_copies: int):
        if not isinstance(total_copies, int) or total_copies < 0:
            raise ValueError("O número total de cópias deve ser um número inteiro maior ou igual a 0.")

        self.__isbn = str(isbn)
        self.title = title       
        self.author = author     
        self.__total_copies = total_copies
        self.__available_copies = total_copies
        self.__borrowed_by = []


    @property
    def isbn(self) -> str:
        """Propriedade apenas de leitura para obter o ISBN."""
        return self.__isbn

    @property
    def title(self) -> str:
        """Propriedade para obter o título do livro."""
        return self.__title

    @title.setter
    def title(self, value: str):
        """Validação: não permitir títulos vazios."""
        if not value or not str(value).strip():
            raise ValueError("O título do livro não pode ser vazio.")
        self.__title = str(value).strip()

    @property
    def author(self) -> str:
        """Propriedade para obter o autor do livro."""
        return self.__author

    @author.setter
    def author(self, value: str):
        """Validação: não permitir autores vazios."""
        if not value or not str(value).strip():
            raise ValueError("O autor do livro não pode ser vazio.")
        self.__author = str(value).strip()

    @property
    def available_copies(self) -> int:
        """Propriedade apenas de leitura para o número de cópias disponíveis."""
        return self.__available_copies

    @property
    def total_copies(self) -> int:
        """Propriedade apenas de leitura para o número total de cópias."""
        return self.__total_copies

    @property
    def borrowed_by(self) -> list:
        """Propriedade apenas de leitura para a lista de membros que emprestaram."""
        return list(self.__borrowed_by)


    def is_available(self) -> bool:
        """Verifica se há cópias disponíveis."""
        return self.__available_copies > 0

    def borrow(self, member_name: str) -> bool:
        """
        Regista o empréstimo de um livro a um membro.
        Validação: não permitir se não houver cópias disponíveis e
        garantir que as cópias disponíveis nunca ficam negativas.
        """
        if not self.is_available() or self.__available_copies <= 0:
            print(f"Empréstimo recusado: Não existem cópias disponíveis de '{self.title}'.")
            return False

        self.__available_copies -= 1
        self.__borrowed_by.append(member_name)
        print(f"Empréstimo registado: '{self.title}' emprestado a {member_name}.")
        return True

    def return_book(self, member_name: str) -> bool:
        if member_name not in self.__borrowed_by:
            print(f"Devolução recusada: O membro '{member_name}' não possui o livro '{self.title}' emprestado.")
            return False

        self.__borrowed_by.remove(member_name)
        if self.__available_copies < self.__total_copies:
            self.__available_copies += 1
        print(f"Devolução registada: '{self.title}' devolvido por {member_name}.")
        return True

    def display_book_info(self):
        """Mostra informações do livro num formato legível."""
        print("-" * 50)
        print(f"Título: {self.title}")
        print(f"Autor: {self.author}")
        print(f"ISBN: {self.isbn}")
        print(f"Cópias Disponíveis: {self.available_copies} / {self.total_copies}")
        membros = ", ".join(self.borrowed_by) if self.borrowed_by else "Nenhum"
        print(f"Emprestado a: {membros}")
        print("-" * 50)


class ReferenceBook(Book):
    
    def __init__(self, isbn: str, title: str, author: str, total_copies: int, location: str):
        super().__init__(isbn, title, author, total_copies)
        self.location = location
        self.__consultations = []

    @property
    def location(self) -> str:
        """Propriedade para obter a localização do livro de referência."""
        return self.__location_in_library

    @location.setter
    def location(self, value: str):
        """Define a localização física na biblioteca."""
        if not value or not str(value).strip():
            raise ValueError("A localização física não pode ser vazia.")
        self.__location_in_library = str(value).strip()

    @property
    def consultations(self) -> list:
        """Propriedade apenas de leitura para obter a lista de consultas."""
        return list(self.__consultations)

    def borrow(self, member_name: str) -> bool:
        """Sobrescreve o método borrow para impedir empréstimos, mostrando mensagem."""
        print(f"Aviso: O livro de referência '{self.title}' não pode ser emprestado para o exterior.")
        return False

    def consult_in_library(self, member_name: str):
        """Regista uma consulta local na biblioteca (sem empréstimo)."""
        self.__consultations.append(member_name)
        print(f"Consulta registada: O membro '{member_name}' consultou '{self.title}' na biblioteca.")

    def display_book_info(self):
        """Sobrescreve para mostrar informações adicionais da referência."""
        super().display_book_info()
        print(f"[Referência] Localização: {self.location}")
        consultas = ", ".join(self.consultations) if self.consultations else "Nenhuma"
        print(f"[Referência] Consultas realizadas: {consultas} (Total: {len(self.consultations)})")
        print("-" * 50)



if __name__ == "__main__":
    print("=== TESTE 1: Classe Base Book ===")
    livro1 = Book("978-0132350884", "Clean Code", "Robert C. Martin", 2)
    livro1.display_book_info()

    # Validações obrigatórias dos setters
    try:
        livro1.title = ""
    except ValueError as e:
        print(f"Validação OK: {e}")

    try:
        livro1.author = "   "
    except ValueError as e:
        print(f"Validação OK: {e}")

    # Validação do ISBN imutável
    try:
        livro1.isbn = "novo-isbn"
    except AttributeError:
        print("Validação OK: Não é possível alterar o ISBN (apenas leitura).")

    # Empréstimos
    livro1.borrow("Alice")
    livro1.borrow("Bob")
    # Tentativa de empréstimo sem cópias disponíveis
    livro1.borrow("Carlos")

    assert livro1.available_copies == 0, "Cópias disponíveis deveriam ser 0"
    assert not livro1.is_available(), "Livro não deveria estar disponível"

    # Tentativa de devolução por membro que não tem o livro
    livro1.return_book("Carlos")

    # Devolução válida
    livro1.return_book("Alice")
    assert livro1.available_copies == 1, "Cópias disponíveis deveriam ser 1"
    assert livro1.is_available(), "Livro deveria estar disponível"

    livro1.display_book_info()

    print("\n=== TESTE 2: Classe Derivada ReferenceBook ===")
    dicionario = ReferenceBook("978-989", "Dicionário da Língua Portuguesa", "Porto Editora", 1, "Sala de Leitura - Estante 3A")
    dicionario.display_book_info()

    # Tentativa de empréstimo (deve ser recusado)
    dicionario.borrow("Daniel")

    # Consultas na biblioteca
    dicionario.consult_in_library("Daniel")
    dicionario.consult_in_library("Eduarda")

    # Atualizar localização
    dicionario.location = "Piso 1 - Reserva Especial"

    dicionario.display_book_info()
    print("Todos os testes foram executados com sucesso!")
