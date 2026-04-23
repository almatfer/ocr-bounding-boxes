# OCR Bounding Boxes

Script para ejecutar GLM OCR en modo self-hosted sobre una imagen y guardar los resultados estructurados: texto extraído, bounding boxes por región y visualización del layout detectado.

## Requisitos

- Servidor mlx-vlm corriendo con el modelo GLM-OCR en `localhost:8080` (en mi caso mlx-vlm porque lo he desplegado localmente desde mi mac, lo importante es tener el modelo desplegado en algún puerto para poder conectarse con él):
  ```bash
  /path/to/.venv/bin/mlx_vlm.server --trust-remote-code --port 8080 --model mlx-community/GLM-OCR-bf16
  ```
- Entorno Python con `glmocr` instalado
- `config.yaml` en la raíz del repositorio con la configuración del pipeline

## Uso

El script puede ejecutarse desde cualquier directorio de trabajo. Localiza automáticamente `config.yaml` relativo a su propia ubicación.

Indicando solo la imagen de entrada (los resultados se guardan en `results/` dentro del repositorio):

```bash
python glm_bounding_boxes.py ruta/a/imagen.png
```

Con directorio de salida personalizado:

```bash
python glm_bounding_boxes.py ruta/a/imagen.png --output-dir /otro/directorio
```

Con configuración alternativa:

```bash
python glm_bounding_boxes.py ruta/a/imagen.png --config /ruta/a/config.yaml
```

## Salida

Por cada imagen procesada se generan en el directorio de salida:

- `<nombre>.md` — texto extraído en formato markdown, organizado por regiones
- `<nombre>.json` — salida estructurada con bbox, polígono y contenido OCR por bloque
- `<nombre>_model.json` — salida orientada al modelo con metadatos de cada región
- `layout_vis/<nombre>.jpg` — visualización del layout con las regiones detectadas

## Archivos principales

- `glm_bounding_boxes.py` — script principal
- `config.yaml` — configuración del pipeline OCR (modelo, prompts por tipo de bloque, directorio del modelo de layout)


## Referencias

Repositorio de GLM-OCR: [zai-org/glm-ocr](https://github.com/zai-org/glm-ocr) 

Despliegue de mlx-vlm: [zai-org/glm-ocr/mlx-deployment](https://github.com/zai-org/GLM-OCR/blob/main/examples/mlx-deploy/README.md)