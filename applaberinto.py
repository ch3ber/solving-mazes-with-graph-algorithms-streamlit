import streamlit as st
from maze_solver import MAZE, START, END, solve_maze_bfs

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
                display_row.append("🚀")  # Inicio
            elif cell == END:
                display_row.append("🏁")  # Fin
            elif cell in path:
                display_row.append("✅")  # Camino encontrado
            elif col == 1:
                display_row.append("⬛")  # Muro
            else:
                display_row.append("⬜")  # Camino libre

        # Un string por fila
        display_maze.append("".join(display_row))

    # Cada fila en una línea distinta
    st.markdown("<br>".join(display_maze), unsafe_allow_html=True)


# Sidebar para controles
st.sidebar.header("Opciones")
algorithm = st.sidebar.selectbox(
    "Selecciona el algoritmo",
    ["BFS", "DFS (no implementado)", "A* (no implementado)"],
)
solve_button = st.sidebar.button("Resolver Laberinto")

# Primero mostramos el laberinto original
render_maze(MAZE)

# Cuando el usuario pulsa el botón
if solve_button:
    if algorithm == "BFS":
        path = solve_maze_bfs(MAZE, START, END)
        if path:
            st.success("¡Camino encontrado con BFS!")
            # Volvemos a renderizar el laberinto, ahora con el camino marcado
            render_maze(MAZE, path)
        else:
            st.error("No se encontró un camino.")
    else:
        st.warning(f"El algoritmo {algorithm} aún no está implementado. Usa BFS.")
