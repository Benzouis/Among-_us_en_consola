import random


from Jugador import Jugador
from Personalidad import Personalidad


class Partida:
    def __init__(self):
        self.ronda = 1
        self.votos_anteriores = {}   # {Jugador: votos recibidos} de la ronda anterior
        self.jugadores = []
        self.crear_jugadores()
        self.yo = self.jugadores[0]

    def crear_jugadores(self):
        roles = ["impostor", "impostor"] + ["tripulante"] * 6
        random.shuffle(roles)
        nombres = ["desconfiado", "confiado", "vengativo", "seguidor", "analitico"]
        for i in range(8):
            personalidad = Personalidad(random.choice(nombres))
            self.jugadores.append(Jugador(i + 1, roles[i], personalidad, i == 0))

    def vivos(self, rol=None):
        lista = []
        for j in self.jugadores:
            if j.vivo and (rol is None or j.rol == rol):
                lista.append(j)
        return lista

    # ---- dificultad según la ronda ----
    def prob_error_testigo(self):
        return max(0.1, 0.6 - 0.15 * (self.ronda - 1))

    def prob_falla_impostor(self):
        return min(0.9, 0.3 + 0.2 * (self.ronda - 1))

    # ---- fases de la ronda ----
    def fase_seguidores(self):
        mas_votado = None
        maximo = 0
        for j in self.votos_anteriores:
            if j.vivo and self.votos_anteriores[j] > maximo:
                maximo = self.votos_anteriores[j]
                mas_votado = j

        if mas_votado is None:
            return

        for j in self.vivos():
            if j.personalidad.nombre == "seguidor":
                j.ver_evento(mas_votado, 1, "seguir")

    def fase_tareas(self):
        for j in self.vivos():
            if j.rol == "impostor":
                falla = random.random() < self.prob_falla_impostor()
            else:
                falla = random.random() < 0.1

            if falla:
                print("Jugador", j.numero, "no completó su tarea")
                for observador in self.vivos():
                    observador.ver_evento(j, 1, "tarea")

    def fase_testigo(self):
        tripulantes = self.vivos("tripulante")
        if len(tripulantes) == 0:
            return

        testigo = random.choice(tripulantes)
        if random.random() < self.prob_error_testigo():
            inocentes = []
            for t in tripulantes:
                if t != testigo:
                    inocentes.append(t)
            if len(inocentes) == 0:
                return
            senalado = random.choice(inocentes)
        else:
            senalado = random.choice(self.vivos("impostor"))

        print("Jugador", testigo.numero, "vio algo y señala al Jugador", senalado.numero)
        for observador in self.vivos():
            observador.ver_evento(senalado, 2, "testigo")

    def mostrar_sospechas(self):
        print("Tus sospechas:")
        for j in self.vivos():
            if j != self.yo:
                print("  Jugador", j.numero, ":", self.yo.sospechas.get(j.numero, 0))

    def votacion(self):
        votos = {}
        lista = []
        for j in self.vivos():
            candidatos = []
            for c in self.vivos():
                if c != j:
                    candidatos.append(c)

            elegido = j.votar(candidatos)
            votos[elegido] = votos.get(elegido, 0) + 1
            lista.append((j, elegido))
            print("Jugador", j.numero, "votó al Jugador", elegido.numero)

        mas = max(votos.values())
        empatados = []
        for j in votos:
            if votos[j] == mas:
                empatados.append(j)

        eliminado = random.choice(empatados)
        eliminado.vivo = False
        print("Eliminado: Jugador", eliminado.numero, "era", eliminado.rol)

        self.votos_anteriores = votos
        self.castigar_votos(lista, eliminado)

    def castigar_votos(self, lista, eliminado):
        for votante, elegido in lista:
            # quien votó por un inocente se vuelve sospechoso
            if elegido == eliminado and eliminado.rol == "tripulante":
                for observador in self.vivos():
                    observador.ver_evento(votante, 1, "voto")

            # los vengativos sospechan de quien votó contra ellos
            if elegido.personalidad.nombre == "vengativo" and elegido.vivo:
                elegido.ver_evento(votante, 2, "venganza")

    def ganador(self):
        if len(self.vivos("impostor")) == 0:
            return "tripulantes"
        if len(self.vivos("tripulante")) <= len(self.vivos("impostor")):
            return "impostores"
        return None

    def jugar(self):
        print("Eres el Jugador 1 y tu rol es:", self.yo.rol)
        if self.yo.rol == "impostor":
            for j in self.jugadores:
                if j.rol == "impostor" and j != self.yo:
                    print("Tu compañero es el Jugador", j.numero)

        while self.ganador() is None:
            
            print("\n--- RONDA", self.ronda, "---")
            self.fase_seguidores()
            self.fase_tareas()
            self.fase_testigo()
            self.fase_asesinato()
            if self.ganador() is not None:
                break
            self.mostrar_sospechas()
            self.votacion()
            self.ronda += 1

        print("\nGanan los", self.ganador())

    def fase_asesinato(self):
        impostores = self.vivos("impostor")
        tripulantes = self.vivos("tripulante")
        if len(impostores) == 0 or len(tripulantes) == 0:
            return

        if self.yo.vivo and self.yo.rol == "impostor":
            print("Tripulantes vivos:")
            for t in tripulantes:
                print("  Jugador", t.numero)
            victima = None
            while victima is None:
                texto = input("¿A quién eliminas? (número): ")
                if texto.isdigit():
                    for t in tripulantes:
                        if t.numero == int(texto):
                            victima = t
                if victima is None:
                    print("Elección no válida")
        else:
            victima = random.choice(tripulantes)

        victima.vivo = False
        print("Jugador", victima.numero, "fue encontrado eliminado")


# ---- para ejecutar el juego ----
partida = Partida()
partida.jugar()