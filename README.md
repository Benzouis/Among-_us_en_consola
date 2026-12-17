# Impostor: juego de deducción en consola

Juego en Python inspirado en los juegos de impostores. Eres el Jugador 1 entre 8 jugadores (2 impostores y 6 tripulantes). En cada ronda hay pistas, una eliminación y una votación para descubrir a los impostores.

## Cómo ejecutarlo

1. Instala [Python 3](https://www.python.org/downloads/) y Visual Studio Code (o Thonny).
2. Abre `impostor.py`.
3. Presiona ▶ (Run).
4. En la terminal, elige una opción del menú.

No necesita librerías externas.

## Reglas

- Al empezar se reparten 2 impostores y 6 tripulantes al azar.
- En cada ronda puede haber tareas falladas y un testigo señala a alguien (puede equivocarse).
- Los impostores eliminan a un tripulante. Si eres impostor, tú eliges a la víctima.
- Todos los jugadores vivos votan. El más votado queda eliminado; si hay empate, se decide al azar.
- Los **tripulantes ganan** si eliminan a los 2 impostores.
- Los **impostores ganan** si quedan tantos impostores como tripulantes, o más.

**No se permite:**

- Votar por ti mismo ni por un jugador eliminado.
- Como impostor, eliminar a tu compañero o a un jugador ya eliminado.

## Cómo se usa

Menú: `1` Jugar, `2` Cómo jugar, `3` Salir. Durante la partida escribes el número del jugador y presionas Enter.

Ejemplo de una partida completa (incluye un voto no permitido):

```text
=== IMPOSTOR ===
1. Jugar
2. Cómo jugar
3. Salir
Elige una opción: 1
Eres el Jugador 1 y tu rol es: tripulante

--- RONDA 1 ---
Jugador 1 no completó su tarea
Jugador 7 vio algo y señala al Jugador 3
Jugador 8 fue encontrado eliminado
Tus sospechas:
  Jugador 2: 0
  Jugador 3: 3
  Jugador 4: 0
  Jugador 5: 0
  Jugador 6: 0
  Jugador 7: 0
Puedes votar por:
  Jugador 2
  Jugador 3
  Jugador 4
  Jugador 5
  Jugador 6
  Jugador 7
¿A quién votas? (número): 1
Voto no válido: no puedes votar por ti ni por un eliminado
¿A quién votas? (número): 5
Jugador 1 votó al Jugador 5
Jugador 2 votó al Jugador 6
Jugador 3 votó al Jugador 1
Jugador 4 votó al Jugador 3
Jugador 5 votó al Jugador 3
Jugador 6 votó al Jugador 3
Jugador 7 votó al Jugador 3
Eliminado: Jugador 3, era impostor
Presiona Enter para continuar...

--- RONDA 2 ---
Jugador 2 no completó su tarea
Jugador 4 vio algo y señala al Jugador 2
Jugador 7 fue encontrado eliminado
Tus sospechas:
  Jugador 2: 6
  Jugador 4: 0
  Jugador 5: 0
  Jugador 6: 0
Puedes votar por:
  Jugador 2
  Jugador 4
  Jugador 5
  Jugador 6
¿A quién votas? (número): 4
Jugador 1 votó al Jugador 4
Jugador 2 votó al Jugador 4
Jugador 4 votó al Jugador 2
Jugador 5 votó al Jugador 2
Jugador 6 votó al Jugador 2
Eliminado: Jugador 2, era impostor
Presiona Enter para continuar...

Ganan los tripulantes

Roles de la partida:
Jugador 1: tripulante, desconfiado
Jugador 2: impostor, vengativo
Jugador 3: impostor, seguidor
Jugador 4: tripulante, vengativo
Jugador 5: tripulante, seguidor
Jugador 6: tripulante, analitico
Jugador 7: tripulante, confiado
Jugador 8: tripulante, analitico

=== IMPOSTOR ===
1. Jugar
2. Cómo jugar
3. Salir
Elige una opción: 3
¡Hasta luego!
```

## Diagrama UML

![Diagrama UML](diagrama_uml.png)

## Las clases

- **Partida:** controla las rondas, las fases, la votación y quién gana.
- **Jugador:** guarda el rol, las sospechas y el voto de cada jugador.
- **Personalidad:** cambia cuánto sospecha un jugador.

## Las relaciones

- **Composición ◆ (Partida y Jugador):** `Partida` crea sus jugadores al construirse (`__init__` llama a `crear_jugadores()`). Si se borra la partida, sus jugadores ya no tienen sentido.
- **Agregación ◇ (Jugador y Personalidad):** la personalidad se crea fuera del jugador y llega por su `__init__`. Varios jugadores pueden compartirla; si se borra un jugador, la personalidad sigue existiendo.

## Autor

Daniel Nogales Quiñones
