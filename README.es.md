<p align="center">
  <img src="assets/icon.png" alt="Star Stroke" width="104">
</p>

<h1 align="center">Star Stroke</h1>

<p align="center">
  <strong>Una fuente en la que cada letra se dibuja con las líneas de una misma estrella.</strong>
</p>

<p align="center">
  <a href="README.md">English</a>
</p>

<p align="center">
  <img src="images/sheet-wide.png" alt="Las mayúsculas a boli sobre estrellas a lápiz" width="100%">
</p>

## Qué es Star Stroke

Las letras son del calígrafo japonés Takumi Tohgu, que las dibuja a mano en dos vídeos, [mayúsculas](https://youtu.be/1h_yybPIuJs) y [minúsculas](https://youtu.be/IOY1i3CpmA0). Este proyecto las convierte en una fuente que se puede instalar y usar para escribir. Los números, las tildes y los signos son añadidos que no salen en los vídeos.

## Cómo funciona

Una estrella son cinco líneas rectas. Cada letra sigue algunas y se salta el resto. En la fuente las letras están estiradas a la misma altura para que funcionen en una línea de texto, y los palos de la p y la q son más largos que en el vídeo.

Los números también siguen la estrella, salvo la base del 8. Las tildes y casi todos los signos son trazos sueltos.

## Qué puedes hacer hoy

- **Escribir en inglés y español** con 93 caracteres: mayúsculas, minúsculas, números, tildes y signos básicos. Aún no hay paréntesis ni símbolos de moneda.
- **Instalar un solo archivo**, [`fonts/StarStroke.ttf`](fonts/StarStroke.ttf).
- **Cambiar una letra** en [`scripts/build.py`](scripts/build.py), donde cada una es una lista corta de puntos de la estrella.

<p align="center">
  <img src="images/preview.png" alt="Todos los caracteres y tres frases en español" width="100%">
</p>

## Ejecutarlo en local

```bash
python -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python scripts/build.py        # la fuente
.venv/bin/python scripts/build_site.py   # la página, en site/index.html
```

## Licencia

Todavía no hay licencia. Las formas de las letras son de Takumi Tohgu, así que elegirla depende de su permiso. `site/assets/InternVariable.woff2` es otra fuente, basada en Inter, con licencia SIL Open Font License 1.1.
