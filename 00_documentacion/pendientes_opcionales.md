# Pendientes opcionales (NO ejecutar sin permiso)

Apunte de cosas que surgieron durante la exploración y que **no son necesarias** para entregar el reto. Se guardan para decidir más adelante.

## 1. OmniFall: solo etiquetas (lo más útil de esta lista)

- Web: https://huggingface.co/datasets/simplexsigil2/omnifall
- Paper: https://arxiv.org/abs/2505.19889
- Licencia: anotaciones **CC BY-NC-SA 4.0**; vídeos CC BY-NC 4.0.
- Descargar **solo los CSV/parquets** (unos MB). **No** bajar el tar de ~9,7 GB.
- Para qué sirve: su taxonomía separa `fall` / `fallen` de `lie_down` / `lying`, e incluye una clase `elderly_65_plus`. Es un argumento concreto para la defensa en el dilema **cama vs suelo** y para justificar el reparto por vídeo/sujeto en vez de por fotogramas.
- No sirve para etiquetar: no trae keypoints COCO.
- Estado: **no descargado**. Requiere permiso explícito.

## 2. GMDCSA-24 (solo como prueba de falsos positivos)

- https://doi.org/10.5281/zenodo.13354453 — CC BY 4.0 verificado en la API de Zenodo, ~1,1 GB.
- 81 caídas + 79 ADL, 3 casas reales, grabaciones de día y de noche. Actores jóvenes y sin pose.
- Aportaría: falsos avisos nocturnos en casa, que es lo que más le falta a UR Fall.
- Estado: **no descargado**. Solo si se decide probar el sistema con más datos externos.

## 3. CAUCAFall (solo casos duros)

- https://data.mendeley.com/datasets/7w7fccy7ky/4 — CC BY 4.0 verificado, ~7,75 GB (cifra del paper).
- 100 vídeos, oclusiones, noche y caída desde sentado ("escurrirse de la silla").
- Estado: **no descargado**. Demasiado grande para el uso actual; se podría muestrear si hiciera falta.

## 4. Tareas locales pendientes (sin descargar nada)

- Extraer fotogramas de los 8 vídeos que tienen zip pero no carpeta de imágenes:
  `fall-06`, `fall-07`, `adl-06`, `adl-22`, `adl-36`, `adl-37`, `adl-38`, `adl-39`.
- Usar los CSV de `01_datos_crudos/urfall/metadatos/` para crear la columna de estado por fotograma (`-1` normal, `0` transición/duda, `1` suelo).

## Regla

Cualquier descarga nueva se pide antes. El material actual (30 caídas + 40 ADL + CSV) es suficiente para el reto.
