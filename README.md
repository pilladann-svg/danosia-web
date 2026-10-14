# danosia-web

Sitio de [Danos IA](https://danosia.app): agentes de IA y automatizaciones para pequeños negocios en Ecuador.

- `site/`: páginas estáticas (inicio, privacidad, términos y eliminación de datos), con su CSS y fuente.
- `Dockerfile` y `nginx.conf`: imagen de nginx que sirve `site/`.

## Publicar

El sitio corre en Easypanel (Hostinger). Para actualizarlo: comprimir el proyecto en `danosia-web.zip`, subirlo en
**Fuente > Subir** del servicio `danosia-web` y pulsar **Implementar**.

## Probar en local

```
docker build -t danosia-web .
docker run --rm -p 8080:80 danosia-web
```

Luego abrir http://localhost:8080.
