import streamlit as st
from maze_solver import (
    MAZE,
    START,
    END,
    solve_maze_bfs,
    solve_maze_dfs,
    solve_maze_astar,
)
import time

st.title("Visualizador de Algoritmo de Búsqueda en Laberinto")


def render_maze(maze, path=None):
    if path is None:
        path = []

    display_maze = []
    for r_idx, row in enumerate(maze):
        display_row = []
        for c_idx, col in enumerate(row):
            cell = (r_idx, c_idx)

            if cell == START:
                display_row.append("🚀")
            elif cell == END:
                display_row.append("🏁")
            elif cell in path:
                display_row.append("✅")
            elif col == 1:
                display_row.append("⬛")
            else:
                display_row.append("⬜")

        display_maze.append("".join(display_row))

    st.markdown("<br>".join(display_maze), unsafe_allow_html=True)


# Sidebar
st.sidebar.header("Opciones")
algorithm = st.sidebar.selectbox(
    "Selecciona el algoritmo",
    ["BFS", "DFS", "A*"],
)
solve_button = st.sidebar.button("Resolver Laberinto")

# Laberinto inicial
render_maze(MAZE)

if solve_button:
    if algorithm == "BFS":
        start_time = time.time()
        path = solve_maze_bfs(MAZE, START, END)
        end_time = time.time()
    elif algorithm == "DFS":
        start_time = time.time()
        path = solve_maze_dfs(MAZE, START, END)
        end_time = time.time()
    else:  # "A*"
        start_time = time.time()
        path = solve_maze_astar(MAZE, START, END)
        end_time = time.time()

    if path:
        st.success(f"¡Camino encontrado con {algorithm}!")
        render_maze(MAZE, path)
    else:
        st.error("No se encontró un camino.")

    final_time = end_time - start_time
    st.sidebar.write(f"Tiempo de ejecución: {final_time:.6f} segundos")
