"""
Reto de caídas · Prueba en directo con la webcam (MIA 5071 · RA2)

Cómo usarlo, en tu ordenador (no en Colab):
    1. pip install ultralytics
    2. Copia best.pt en la misma carpeta que este programa.
    3. Pega tu función decidir() del notebook 11 donde pone ✏️.
    4. python 12_caidas_camara.py            -> usa la webcam
       python 12_caidas_camara.py video1.mp4 -> usa un vídeo
    5. Pulsa la tecla q para salir.
"""
import os
import sys
import cv2
import numpy as np
from ultralytics import YOLO

PUNTOS = ['nariz', 'ojo_izq', 'ojo_der', 'oreja_izq', 'oreja_der',
          'hombro_izq', 'hombro_der', 'codo_izq', 'codo_der',
          'muneca_izq', 'muneca_der', 'cadera_izq', 'cadera_der',
          'rodilla_izq', 'rodilla_der', 'tobillo_izq', 'tobillo_der']

SEGUNDOS_AVISO = 2          # ✏️ el mismo valor que en el notebook


def punto(fila, nombre):
    return np.array([fila[nombre + '_x'], fila[nombre + '_y']])


def angulo(a, b, c):
    ba, bc = a - b, c - b
    cos = np.dot(ba, bc) / (np.linalg.norm(ba) * np.linalg.norm(bc) + 1e-6)
    return float(np.degrees(np.arccos(np.clip(cos, -1, 1))))


def inclinacion(arriba, abajo):
    dx, dy = arriba[0] - abajo[0], abajo[1] - arriba[1]
    return float(abs(np.degrees(np.arctan2(dx, dy))))


# ✏️ PEGA AQUÍ TU FUNCIÓN decidir() DEL NOTEBOOK 11
def decidir(fila):
    if fila['persona'] == 0:
        return 'duda'
    return 'normal'


def fila_de(resultado):
    """Convierte lo que ve el modelo en una fila igual que la de la tabla del notebook."""
    fila = {'persona': 0}
    if len(resultado.boxes) > 0:
        fila['persona'] = 1
        i = int(resultado.boxes.conf.argmax())
        for k, nombre in enumerate(PUNTOS):
            fila[nombre + '_x'] = float(resultado.keypoints.xy[i][k][0])
            fila[nombre + '_y'] = float(resultado.keypoints.xy[i][k][1])
            fila[nombre + '_conf'] = float(resultado.keypoints.conf[i][k])
    return fila


fuente = sys.argv[1] if len(sys.argv) > 1 else 0          # 0 = la webcam
modelo = YOLO('best.pt' if os.path.exists('best.pt') else 'yolo26n-pose.pt')
camara = cv2.VideoCapture(fuente)
fps = camara.get(cv2.CAP_PROP_FPS) or 30                   # algunas webcams no lo dicen: suponemos 30

seguidos = 0
while True:
    ok, imagen = camara.read()
    if not ok:
        break
    resultado = modelo(imagen, verbose=False)[0]
    estado = decidir(fila_de(resultado))
    seguidos = seguidos + 1 if estado == 'suelo' else 0
    aviso = seguidos >= SEGUNDOS_AVISO * fps

    dibujo = resultado.plot(boxes=False)
    texto = estado + ('  AVISO' if aviso else '')
    color = (0, 0, 255) if aviso else (255, 255, 255)
    cv2.putText(dibujo, texto, (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.2, color, 3)
    cv2.imshow('Reto de caidas (q para salir)', dibujo)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camara.release()
cv2.destroyAllWindows()
