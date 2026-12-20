import random
import os
import platform

# Lista de canciones (asegúrate de tener estos archivos en el directorio o cambia la ruta a los archivos)
canciones = [
    "cancion1.mp3",
    "cancion2.mp3",
    "cancion3.mp3",
    "cancion4.mp3",
]

def reproducir_cancion(cancion):
    sistema = platform.system()
    if sistema == "Windows":
        os.startfile(cancion)
    elif sistema == "Darwin":  # macOS
        os.system(f"afplay {cancion}")
    elif sistema == "Linux":
        os.system(f"mpg321 {cancion}")
    else:
        print("Sistema operativo no soportado para la reproducción automática.")

def escoger_musica_aleatoria():
    cancion_aleatoria = random.choice(canciones)
    print(f"Seleccionando la canción: {cancion_aleatoria}")
    reproducir_cancion(cancion_aleatoria)

if __name__ == "__main__":
    escoger_musica_aleatoria()
