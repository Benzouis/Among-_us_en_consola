import random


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
        personalidades = []
        for nombre in ["desconfiado", "confiado", "vengativo", "seguidor", "analitico"]:
            personalidades.append(Personalidad(nombre))

        for i in range(8):
            personalidad = random.choice(personalidades)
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
                print(f"Jugador {j.numero} no completó su tarea")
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

        print(f"Jugador {testigo.numero} vio algo y señala al Jugador {senalado.numero}")
        for observador in self.vivos():
            observador.ver_evento(senalado, 2, "testigo")

    def mostrar_sospechas(self):
        print("Tus sospechas:")
        for j in self.vivos():
            if j != self.yo:
                print(f"  Jugador {j.numero}: {self.yo.sospechas.get(j.numero, 0)}")

    def votacion(self):
        votos = {}
        lista = []
        for j in self.vivos():
            candidatos = []
            for c in self.vivos():
                if c != j:
                    candidatos.append(c)

            if j == self.yo:
                print("Puedes votar por:")
                for c in candidatos:
                    print(f"  Jugador {c.numero}")

            elegido = j.votar(candidatos)
            votos[elegido] = votos.get(elegido, 0) + 1
            lista.append((j, elegido))
            print(f"Jugador {j.numero} votó al Jugador {elegido.numero}")

        mas = max(votos.values())
        empatados = []
        for j in votos:
            if votos[j] == mas:
                empatados.append(j)

        eliminado = random.choice(empatados)
        eliminado.vivo = False
        print(f"Eliminado: Jugador {eliminado.numero}, era {eliminado.rol}")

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

    def mostrar_final(self):
        print("\nRoles de la partida:")
        for j in self.jugadores:
            print(f"Jugador {j.numero}: {j.rol}, {j.personalidad.nombre}")

    def jugar(self):
        print(f"Eres el Jugador 1 y tu rol es: {self.yo.rol}")
        if self.yo.rol == "impostor":
            for j in self.jugadores:
                if j.rol == "impostor" and j != self.yo:
                    print(f"Tu compañero es el Jugador {j.numero}")

        while self.ganador() is None:
            
            print(f"\n--- RONDA {self.ronda} ---")
            self.fase_seguidores()
            self.fase_tareas()
            self.fase_testigo()
            self.fase_asesinato()
            if self.ganador() is not None:
                break
            self.mostrar_sospechas()
            self.votacion()
            input("Presiona Enter para continuar...")
            self.ronda += 1

        print(f"\nGanan los {self.ganador()}")
        self.mostrar_final()

    def fase_asesinato(self):
        impostores = self.vivos("impostor")
        tripulantes = self.vivos("tripulante")
        if len(impostores) == 0 or len(tripulantes) == 0:
            return

        if self.yo.vivo and self.yo.rol == "impostor":
            print("Tripulantes vivos:")
            for t in tripulantes:
                print(f"  Jugador {t.numero}")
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
        print(f"Jugador {victima.numero} fue encontrado eliminado")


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
                print("Voto no válido: no puedes votar por ti ni por un eliminado")

        if self.rol == "impostor":
            tripulantes = []
            for c in candidatos:
                if c.rol == "tripulante":
                    tripulantes.append(c)
            return random.choice(tripulantes)

        return self.mas_sospechoso(candidatos)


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


# ---- programa principal ----
opcion = ""
while opcion != "3":
    print("\n=== IMPOSTOR ===")
    print("1. Jugar")
    print("2. Cómo jugar")
    print("3. Salir")
    opcion = input("Elige una opción: ")

    if opcion == "1":
        partida = Partida()
        partida.jugar()
    elif opcion == "2":
        print("Hay 8 jugadores: 2 impostores y 6 tripulantes.")
        print("Los tripulantes ganan si eliminan a los 2 impostores.")
        print("Los impostores ganan si igualan en número a los tripulantes.")
        print("No puedes votar por ti ni por un jugador eliminado.")
    elif opcion == "3":
        print("¡Hasta luego!")
    else:
        print("Opción no válida")
