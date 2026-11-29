class Lampada:
    def __init__(self, divisao, ligada=False):
        self.divisao = divisao
        self.ligada = ligada

    def ligar(self):
        self.ligada = True

    def desligar(self):
        self.ligada = False
    
    def descricao(self):
        estado = ""
        if self.ligada == True:
            estado = "ligada"
        else:
            estado = "desligada"
        return f"{self.divisao}: {estado}"

sala = Lampada("Sala")
quarto = Lampada("Quarto")
sala.ligar()
assert sala.ligada is True
assert quarto.ligada is False
assert sala.descricao() == "Sala: ligada"
sala.desligar()
assert sala.descricao() == "Sala: desligada"
