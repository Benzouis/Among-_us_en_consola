class Personalidad:
    def __init__(self, nombre):
        # desconfiado, confiado, vengativo, seguidor o analitico
        self.nombre = nombre

    def ajustar(self, puntos):
        if self.nombre == "desconfiado":
            puntos = puntos + 1
        elif self.nombre == "confiado":
            puntos = puntos - 1

        if puntos < 0:
            puntos = 0

        return puntos