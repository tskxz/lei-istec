class CarteiraDigital:
    def __init__(self, titular, saldo=0):
        if saldo < 0:
            raise ValueError("O saldo inicial não pode ser negativo.")
        self.titular = titular
        self.saldo = saldo

    def depositar(self, valor):
        if valor <= 0:
            raise ValueError("O valor do depósito deve ser positivo.")
        self.saldo += valor

    def pagar(self, valor):
        if valor <= 0:
            raise ValueError("O valor do pagamento deve ser positivo.")
        if valor > self.saldo:
            raise ValueError("Saldo insuficiente para efetuar o pagamento.")
        self.saldo -= valor

    def consultar_saldo(self):
        return self.saldo


carteira = CarteiraDigital("Ana", 100)

carteira.depositar(50)
carteira.pagar(30)

assert carteira.consultar_saldo() == 120
assert carteira.consultar_saldo() == 120

try:
    carteira.pagar(200)
except ValueError:
    print("Pagamento recusado.")
else:
    raise AssertionError("O pagamento deveria ter sido recusado.")

assert carteira.consultar_saldo() == 120

