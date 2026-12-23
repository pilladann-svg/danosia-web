# danosia-web

Sitio de [Danos IA](https://danosia.app): agentes de IA y automatizaciones para pequeños negocios en Ecuador.

- `site/`: lo que se publica. La portada, las 5 páginas de rubro, la 404, `robots.txt`, `sitemap.xml`, `llms.txt`,
  `css/` e `img/` los **genera** `build.py`; las páginas de privacidad, términos, eliminación de datos y `/conectar/`
  se editan a mano y el generador no las toca.
- `datos.py`: todos los textos de la web de ventas (de tú, sin precios ni nombres de clientes).
- `build.py`, `iconos.py`, `rubrica.py`, `assets/web.css`, `fuentes-img/`: el generador y sus piezas.
- `Dockerfile` y `nginx.conf`: imagen de nginx que sirve `site/`.

## Generar el sitio

```
python -I build.py      # escribe site/ desde datos.py
python -I revisar.py    # rúbrica SEO/AEO: cada página "OK" y código de salida 0
python -I -m unittest discover -s tests -t .   # pruebas
python -I empaquetar.py # arma danosia-web.zip para Easypanel
```

Para cambiar un texto: editar `datos.py` y volver a correr los cuatro comandos.

## Publicar

El sitio corre en Easypanel (Hostinger). Para actualizarlo: correr `python -I empaquetar.py` (arma `danosia-web.zip`), subirlo en
**Fuente > Subir** del servicio `danosia-web` y pulsar **Implementar**.

## Probar en local

```
docker build -t danosia-web .
docker run --rm -p 8080:80 danosia-web
```

Luego abrir http://localhost:8080.
