# CI/CD Landing - Esteban Apolo

Proyecto Flask personalizado basado en una landing page, adaptado para prÃ¡ctica de CI/CD.

## Autor
- **Nombre:** Esteban Apolo
- **GitHub:** [mimisg130613-code](https://github.com/mimisg130613-code)

## Cambios respecto al proyecto original
- Landing rediseÃ±ada con identidad personal (nombre, estilo, secciones y contenido).
- Paleta de colores y estructura visual diferentes.
- Se agregÃ³ endpoint `/salud` para verificaciÃ³n rÃ¡pida.
- Workflow de GitHub Actions actualizado para publicar imagen en GHCR con el usuario `mimisg130613-code`.
- Dockerfile y dependencias ajustados/limpiados.

## Ejecutar localmente
```bash
python -m venv venv
# Windows
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Abrir en: `http://localhost:5000`

## Docker
```bash
docker build -t ci-cd-esteban .
docker run -p 5000:5000 ci-cd-esteban
```

## CI/CD
El workflow `.github/workflows/ci-cd-landing.yml`:
- instala dependencias,
- valida la sintaxis de `app.py`,
- construye la imagen Docker,
- publica la imagen en `ghcr.io/mimisg130613-code/trabajo-en-clase-tend`.



