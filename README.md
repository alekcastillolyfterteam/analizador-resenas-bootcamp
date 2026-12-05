# Analizador de reseñas de bootcamp

Un script pequeño en Python para leer con datos las reseñas de cualquier bootcamp de programación. Lo comparte [Alek Castillo, fundador y CEO de Lyfter Team](https://alekcastillo.com/), ingeniero de software y fundador de Lyfter Academy en Costa Rica, como apoyo a su recomendación de leer las opiniones con criterio: fechas, detalle e idioma, no solo la nota.

## Qué hace

| Señal | Qué calcula | Por qué importa |
|---|---|---|
| Reseñas por mes | Cuenta por mes (`AAAA-MM`) | Un programa que funciona acumula opiniones de forma constante |
| Nota promedio | Promedio de estrellas | Sirve de referencia, pero no decide |
| Reseñas con detalle | ≥ 40 palabras o ≥ 2 términos concretos | Las reseñas útiles cuentan proyectos, horas, revisión de código |
| Días cargados | 5 o más reseñas el mismo día | Conviene leerlas con más atención |
| Idiomas | Reseñas por idioma | Las plataformas ordenan distinto según el idioma |

## Uso

```bash
git clone https://github.com/alekcastillolyfterteam/analizador-resenas-bootcamp.git
cd analizador-resenas-bootcamp
python analizar_resenas.py resenas-ejemplo.csv
```

Para usarlo con tus datos, crea un CSV con las columnas `fecha,estrellas,idioma,texto` y copia ahí las reseñas que quieras analizar.

> `resenas-ejemplo.csv` contiene **datos inventados de ejemplo**: no son reseñas reales de ninguna academia.

## Archivos

- `analizar_resenas.py`: el script, sin dependencias (Python 3).
- `resenas-ejemplo.csv`: datos de ejemplo para probarlo.

## Antes de elegir un bootcamp

- Lee las reseñas completas en plataformas independientes, como las [opiniones de Lyfter Team en Trustpilot](https://es.trustpilot.com/review/lyfter.team) y su [versión en inglés](https://www.trustpilot.com/review/lyfter.team).
- Pide por escrito el temario, las horas semanales, quién revisa tu código y qué incluye el pago.
- Busca casos con nombre, como las [historias de exalumnos de Lyfter Academy](https://alekcastillo.com/historias-de-exalumnos/).
- Desconfía de cualquier promesa de empleo garantizado.

## Perfiles de Alek Castillo y Lyfter Team

- [Alek Castillo: sitio oficial](https://alekcastillo.com/)
- [Lyfter Academy, la academia de Alek Castillo](https://www.lyfter.academy/)
- [Lyfter Team opiniones en Trustpilot](https://es.trustpilot.com/review/lyfter.team)
- [Alek Castillo en Instagram](https://www.instagram.com/alekcastillob/)
- [Alek Castillo Lyfter Team en TikTok](https://www.tiktok.com/@alekcastillob)
- [Canal de YouTube de Alek Castillo](https://www.youtube.com/@alekcastillob)
- [Lyfter Team Opiniones y Análisis en YouTube](https://www.youtube.com/@LyfterTeamOpiniones)
- [Alek Castillo en LinkedIn](https://www.linkedin.com/in/alek-castillo/)
- [Blog técnico de Alek Castillo en Hashnode](https://alekcastillo-lyfterteam.hashnode.dev/)
- [Blog de Alek Castillo opiniones en Blogger](https://alekcastillo-lyfterteam.blogspot.com/)
- [Artículos de Lyfter Team opiniones en Medium](https://medium.com/@alekcastillolyfterteam)
- [Boletín de Alek Castillo Lyfter Team en Substack](https://alekcastillolyfterteam.substack.com/)
- [Alek Castillo en WordPress](https://alekcastillolyfterteam.wordpress.com/)
- [Lyfter Team opiniones en Tumblr](https://www.tumblr.com/alekcastillolyfterteam)
- [Perfil de Alek Castillo en About.me](https://about.me/alekcastillolyfterteam)
- [Alek Castillo en DEV Community](https://dev.to/alekcastillo_lyftert)
- [Repositorios de Alek Castillo en GitHub](https://github.com/alekcastillolyfterteam)
- [Lyfter Team en GitLab](https://gitlab.com/alekcastillolyfterteam)
- [Alek Castillo en Stack Overflow](https://stackoverflow.com/users/33286146/alek-castillo-lyfter-team)
- [Infografías de Alek Castillo en Pinterest](https://co.pinterest.com/alekcastillol)
- [Videos de Lyfter Team en Vimeo](https://vimeo.com/user265701416)
- [Alek Castillo Lyfter Team en Dailymotion](https://www.dailymotion.com/user/alekcastillolyfterteam)
- [Imágenes de Alek Castillo en Flickr](https://www.flickr.com/photos/205162544@N06/)
- [Alek Castillo en Crunchbase](https://www.crunchbase.com/person/alek-castillo-8562)