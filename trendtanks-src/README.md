# Fuente del sitio Trendtanks
Sitio publicado: carpeta `../trendtanks` (Render, static site srv-dcr7lc142hec73ddnrng, https://trendtanks.onrender.com).
Para actualizar: copiar esta carpeta a /home/claude/tt, editar webgen/web.py (noticias en N, publicaciones de LinkedIn en P), correr
`python3 webgen/web.py && python3 webgen/check.py`, copiar /home/claude/tt/web sobre `trendtanks/`, hacer commit con "[skip render]"
(para no redesplegar los demás sitios del repositorio), push y lanzar el deploy solo del servicio de Trendtanks.
Fecha de una publicación de LinkedIn: (id >> 22) en milisegundos. Portada: EVENTOS primero (hasta 9, una marca por espacio, lo más nuevo primero; lista PORTADA). Las campañas van aparte (lista CAMP). Sin botón en la cabecera.
Publicar solo cuando Miguel diga "publica" o "súbelo".
