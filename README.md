# pose-fall-monitor

Fall detection from video using YOLO pose estimation and temporal rules, built on the UR Fall dataset (30 falls + 40 ADL). Class project.

## Layout
- `00_documentacion/` — challenge statement, labelling guide and notes.
- `01_datos_crudos/urfall/metadatos/` — included CSV labels and per-frame times.
- `02_fotogramas/` — extracted frames, NOT versioned (regenerate locally).
- `05_modelo/` — weights, NOT versioned (downloaded at runtime).
- `scripts/` — training/inference notebooks and camera script.

## Setup
```bash
pip install -r requirements.txt
```
The first YOLO call downloads `yolo26n-pose.pt` automatically.

## Data
UR Fall videos are not redistributed here. Download them from the original source and place the RGB zips in `01_datos_crudos/urfall/adl/` and `.../caidas/`. See `NOTICE.md`.

## Workflow
1. `python scripts/extraer_fotogramas.py`
2. `scripts/10_Reto_caidas_entrenar_pose.ipynb` — pose training
3. `scripts/11_Reto_caidas_video_reglas.ipynb` — rule-based video evaluation
4. `python scripts/12_caidas_camara.py` — webcam demo

## Limitations
Single-class pose model, rule-based decision, no temporal classifier trained on this repo. Evaluated only on UR Fall; no external validation yet.
