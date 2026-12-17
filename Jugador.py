import random



class Jugador:
    def __init__(self, numero, rol, personalidad, es_usuario=False):
        self.numero = numero
        self.rol = rol
        self.personalidad = personalidad
        self.es_usuario = es_usuario
        self.vivo = True
        self.sospechas = {}          # {numero del otro jugador: puntos}
        self.tareas_falladas = {}    # {numero del otro jugador: veces que lo vio fallar}

    def ver_evento(self, sujeto, puntos, tipo):
        if sujeto.numero == self.numero:
            return

        if tipo == "tarea":
            veces = self.tareas_falladas.get(sujeto.numero, 0) + 1
            self.tareas_falladas[sujeto.numero] = veces
            if self.personalidad.nombre == "analitico" and veces > 1:
                puntos = puntos + 1

        actual = self.sospechas.get(sujeto.numero, 0)
        if actual > 0:
            puntos = puntos + 1      # efecto bola de nieve

        puntos = self.personalidad.ajustar(puntos)
        self.sospechas[sujeto.numero] = actual + puntos

    def mas_sospechoso(self, candidatos):
        maximo = -1
        for c in candidatos:
            if self.sospechas.get(c.numero, 0) > maximo:
                maximo = self.sospechas.get(c.numero, 0)

        empatados = []
        for c in candidatos:
            if self.sospechas.get(c.numero, 0) == maximo:
                empatados.append(c)
        return random.choice(empatados)

    def votar(self, candidatos):
        if self.es_usuario:
            while True:
                texto = input("¿A quién votas? (número): ")
                if texto.isdigit():
                    for c in candidatos:
                        if c.numero == int(texto):
                            return c
                print("Voto no válido")

        if self.rol == "impostor":
            tripulantes = []
            for c in candidatos:
                if c.rol == "tripulante":
                    tripulantes.append(c)
            return random.choice(tripulantes)

        return self.mas_sospechoso(candidatos)