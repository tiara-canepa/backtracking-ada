# Backtracking

Repositorio de la presentación para el curso de **Análisis y Diseño de
Algoritmos** de la Universidad de Tarapacá. La presentación se puede ver
[aquí](https://www.canva.com/design/DAG7WlaGq7E/EUTcR-ZErcrSYw6EWr-JKQ/edit?utm_content=DAG7WlaGq7E&utm_campaign=designshare&utm_medium=link2&utm_source=sharebutton).

Muestra el funcionamiento de la técnica junto con 3 casos en donde se puede
aplicar.

## N Reinas

Dado un tablero de ajedrez de nxn, se pueden colocar reinas en cada
fila/columna sin que se ataquen unas a otras.

### Uso

```bash
python3 naiveQueens.py
python3 optimizedQueens.py
```

`naiveQueens` es una implementación sin backtracking, solo recursión.
`optimizedQueens` es una implementación con backtracking y arreglos para las
diagonales del tablero, que corre un poco más rápido (soporta hasta n = 14
antes de tomar tiempos exagerados).

## Puzzle Criptoaritmético

Dadas 3 palabras, se debe asignar un número a cada letra sin repetirse, tal que
se cumpla la ecuación, que es de la forma:

```
  PALABRA
+ PALABRA
---------
= PALABRA
```

### Uso

```bash
python3 main.py
python3 allSolutions.py
```

`main.py` es una implementación que entrega la
primera solución que encuentra, mientras que `allSolutions.py`
entrega todas las soluciones posibles.

## Resolvedor de Sudokus

Resolvedor de sudokus usando backtracking. Entrega una visualización del
proceso de resolución usando [Streamlit](https://streamlit.io).

Viene con dos tableros de ejemplo, uno más sencillo que el otro. El cuello de
botella más grande en estas implementaciones es mostrar el progreso (o imprimir
a la pantalla), lo que causa que el segundo tablero no termine nunca si se
quiere ver su progreso.

La aplicación tiene un slider para seleccionar la velocidad en que se resuelve
el tablero. Notar que actualmente se debe escoger una velocidad **antes** de
empezar la resolución, pues la aplicación se reinicia en cada cambio de UI.

### Uso

Se necesita tener un entorno virtual con Streamlit. Primero se debe activar
el entorno virtual:

```bash
source .venv/bin/activate
```

Luego se puede correr la aplicación de Streamlit:

```bash
streamlit run sudokuSolver.py
```
