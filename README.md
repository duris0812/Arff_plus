# Arff_plus (Render-ready)

Mini app en Django para visualizar archivos .arff (subida local o URL de GitHub raw) y mostrar una vista previa con algunas distribuciones.

## Despliegue en Render

1) Crear servicio Web en Render (Build Command vacío y Start Command tomado del `Procfile`).

2) Variables de entorno recomendadas:
- SECRET_KEY: una clave segura
- DEBUG: False
- ALLOWED_HOSTS: tu-dominio.onrender.com
- RENDER_EXTERNAL_HOSTNAME: tu-dominio.onrender.com

3) Requisitos de estáticos
- Whitenoise ya está configurado en `MIDDLEWARE`.
- Los estáticos se publican en `staticfiles/` (Render ejecuta collectstatic automáticamente si detecta Django).

4) Base de datos
- Por defecto usa SQLite. Si agregas Postgres, define `DATABASE_URL` y se configurará automáticamente.

## Ejecutar localmente

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Visita http://127.0.0.1:8000/

## Notas

- Plantillas en `analyzer/templates/` con `base.html` y `analyze.html`.
- Estilos ligeros en `static/style.css`.

## API

Endpoints:

- GET `/api/health/` -> `{ "status": "ok" }`

- POST `/api/analyze/`
	- multipart/form-data:
		- `source=upload` y archivo en `file` (o `arff_file`), o
		- `source=github` y `github_url=https://...`
		- opcional: `include_plots=true|false`, `head_rows=50`
	- application/json:
		```json
		{
			"source": "raw" | "github",
			"arff_content": "...",          // si source=raw
			"file_name": "opcional.arff",
			"github_url": "https://...",    // si source=github
			"include_plots": true,
			"head_rows": 50
		}
		```

Respuesta (ejemplo):

```json
{
	"file_name": "dataset.arff",
	"num_rows": 1000,
	"num_cols": 42,
	"columns": ["c1", "c2", "..."],
	"dtypes": {"c1": "int64", "c2": "object"},
	"head": [{"c1": 1, "c2": "a"}, {"c1": 2, "c2": "b"}],
	"protocol_col": "protocol_type",
	"distributions": {
		"protocol_type": {
			"dataset": {"tcp": 600, "udp": 300, "icmp": 100},
			"train": {"tcp": 360, "udp": 180, "icmp": 60},
			"val": {"tcp": 120, "udp": 60, "icmp": 20},
			"test": {"tcp": 120, "udp": 60, "icmp": 20}
		}
	},
	"plots": {"prot_full": "data:image/png;base64,..."}
}
```

Ejemplos:

```bash
# multipart upload
curl -F source=upload -F file=@/path/al/archivo.arff http://127.0.0.1:8000/api/analyze/

# JSON con URL de GitHub raw
curl -H "Content-Type: application/json" \
		 -d '{"source":"github","github_url":"https://raw.githubusercontent.com/user/repo/main/data.arff","include_plots":true}' \
		 http://127.0.0.1:8000/api/analyze/

# JSON con contenido raw
curl -H "Content-Type: application/json" \
		 -d '{"source":"raw","file_name":"ejemplo.arff","arff_content":"@relation ..."}' \
		 http://127.0.0.1:8000/api/analyze/
```
