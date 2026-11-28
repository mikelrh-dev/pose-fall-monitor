import cv2
from pathlib import Path

CADA = 5  # Extraer 1 de cada 5 fotogramas

carpeta = Path(__file__).resolve().parent
salida = carpeta / "fotogramas"
salida.mkdir(exist_ok=True)

videos = sorted(carpeta.glob("*.mp4"))

print(f"Carpeta: {carpeta}")
print(f"Vídeos encontrados: {len(videos)}")

if not videos:
    print("No se han encontrado vídeos MP4.")
    exit()

for video_ruta in videos:

    print(f"\nProcesando: {video_ruta.name}")

    destino = salida / video_ruta.stem
    destino.mkdir(parents=True, exist_ok=True)

    cap = cv2.VideoCapture(str(video_ruta))

    if not cap.isOpened():
        print("ERROR: No se puede abrir el vídeo.")
        continue

    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    fps = cap.get(cv2.CAP_PROP_FPS)

    indice = 0
    guardados = 0

    while True:

        correcto, frame = cap.read()

        if not correcto:
            break

        if indice % CADA == 0:

            nombre = destino / f"frame_{indice:06d}.jpg"

            # Codificar imagen en formato JPG
            correcto, buffer = cv2.imencode(".jpg", frame)

            if correcto:
                # Guardar utilizando Python (compatible con rutas Unicode)
                nombre.write_bytes(buffer.tobytes())
                guardados += 1
            else:
                print(f"Error al codificar fotograma {indice}")

        indice += 1

    cap.release()

    print(f"Fotogramas originales: {total}")
    print(f"Fotogramas leídos: {indice}")
    print(f"Fotogramas guardados: {guardados}")
    print(f"Carpeta: {destino}")

print("\nExtracción finalizada.")
