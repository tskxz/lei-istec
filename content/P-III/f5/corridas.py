class RacingSeries:

    def __init__(self, name: str, drivers: list[str]):
        self.name = name
        self.drivers = list(drivers)
        
        self.points = {driver: 0 for driver in self.drivers}

    def get_points(self, position: int) -> int:
        """
        Devolve os pontos atribuídos a uma posição de chegada (1-indexed).
        Este método deve ser sobrescrito pelas subclasses com as suas regras específicas.
        """
        return 0

    def add_race_result(self, finishing_order: list[str]):
        """
        Recebe uma lista de nomes de pilotos pela ordem de chegada (1º, 2º, 3º...)
        e atualiza a pontuação total de cada piloto.
        """
        for index, driver in enumerate(finishing_order):
            position = index + 1
            pts = self.get_points(position)

            if driver not in self.points:

                self.drivers.append(driver)
                self.points[driver] = 0

            self.points[driver] += pts

    def get_standings(self) -> list[tuple[str, int]]:
        """
        Devolve uma lista ordenada de tuplos (nome_piloto, pontos)
        em ordem descendente de pontuação.
        """
        return sorted(self.points.items(), key=lambda item: item[1], reverse=True)

    def display_standings(self):
        """Imprime a classificação atual do campeonato num formato legível."""
        standings = self.get_standings()
        print(f"\n{'=' * 45}")
        print(f" Classificação: {self.name}")
        print(f"{'=' * 45}")
        print(f"{'Pos.':<6} {'Piloto':<25} {'Pontos':>8}")
        print(f"{'-' * 45}")

        for pos, (driver, pts) in enumerate(standings, start=1):
            print(f"{f'{pos}º':<6} {driver:<25} {pts:>8} pts")
        print(f"{'=' * 45}\n")


class FormulaSeries(RacingSeries):

    POINTS_TABLE = {
        1: 25,
        2: 18,
        3: 15,
        4: 12,
        5: 10,
        6: 8,
        7: 6,
        8: 4,
        9: 2,
        10: 1,
    }

    def get_points(self, position: int) -> int:
        return self.POINTS_TABLE.get(position, 0)


class MotoGPSeries(RacingSeries):
   

    POINTS_TABLE = {
        1: 25,
        2: 20,
        3: 16,
        4: 13,
        5: 11,
        6: 10,
        7: 9,
        8: 8,
        9: 7,
        10: 6,
        11: 5,
        12: 4,
        13: 3,
        14: 2,
        15: 1,
    }

    def get_points(self, position: int) -> int:
        return self.POINTS_TABLE.get(position, 0)


class VintageSeries(RacingSeries):
   

    def get_points(self, position: int) -> int:
        return max(0, 11 - position)


if __name__ == "__main__":
    
    pilotos_f1 = [
        "Max Verstappen",
        "Lewis Hamilton",
        "Charles Leclerc",
        "Lando Norris",
        "Fernando Alonso",
        "George Russell",
    ]

    pilotos_motogp = [
        "Francesco Bagnaia",
        "Jorge Martín",
        "Marc Márquez",
        "Brad Binder",
        "Maverick Viñales",
    ]

    pilotos_vintage = [
        "Ayrton Senna",
        "Alain Prost",
        "Niki Lauda",
        "James Hunt",
        "Jackie Stewart",
    ]

    f1_championship = FormulaSeries("Campeonato Mundial de Fórmula 1", pilotos_f1)
    motogp_championship = MotoGPSeries("Campeonato do Mundo de MotoGP", pilotos_motogp)
    vintage_championship = VintageSeries("Troféu Vintage Clássicos", pilotos_vintage)

    
    f1_championship.add_race_result([
        "Max Verstappen", "Lewis Hamilton", "Charles Leclerc", "Lando Norris", "Fernando Alonso", "George Russell"
    ])
    f1_championship.add_race_result([
        "Charles Leclerc", "Max Verstappen", "Lando Norris", "Lewis Hamilton", "George Russell", "Fernando Alonso"
    ])
    f1_championship.add_race_result([
        "Lando Norris", "Max Verstappen", "Lewis Hamilton", "Charles Leclerc", "Fernando Alonso", "George Russell"
    ])

    motogp_championship.add_race_result([
        "Jorge Martín", "Francesco Bagnaia", "Marc Márquez", "Brad Binder", "Maverick Viñales"
    ])
    motogp_championship.add_race_result([
        "Francesco Bagnaia", "Marc Márquez", "Jorge Martín", "Maverick Viñales", "Brad Binder"
    ])
    motogp_championship.add_race_result([
        "Marc Márquez", "Jorge Martín", "Francesco Bagnaia", "Brad Binder", "Maverick Viñales"
    ])

    vintage_championship.add_race_result([
        "Ayrton Senna", "Alain Prost", "Niki Lauda", "James Hunt", "Jackie Stewart"
    ])
    vintage_championship.add_race_result([
        "Alain Prost", "Ayrton Senna", "Jackie Stewart", "Niki Lauda", "James Hunt"
    ])
    vintage_championship.add_race_result([
        "Niki Lauda", "Ayrton Senna", "Alain Prost", "James Hunt", "Jackie Stewart"
    ])

    f1_championship.display_standings()
    motogp_championship.display_standings()
    vintage_championship.display_standings()
