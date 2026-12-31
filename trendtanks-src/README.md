# Fuente del sitio Trendtanks
Sitio publicado: carpeta `../trendtanks` (Render, static site srv-dcr7lc142hec73ddnrng, https://trendtanks.onrender.com).
Para actualizar: copiar esta carpeta a /home/claude/tt, editar webgen/web.py (noticias en N, publicaciones de LinkedIn en P), correr
`python3 webgen/web.py && python3 webgen/check.py`, copiar /home/claude/tt/web sobre `trendtanks/`, hacer commit con "[skip render]"
(para no redesplegar los demás sitios del repositorio), push y lanzar el deploy solo del servicio de Trendtanks.
Fecha de una publicación de LinkedIn: (id >> 22) en milisegundos. Portada: EVENTOS primero (hasta 9, una marca por espacio, lo más nuevo primero; lista PORTADA). Las campañas van aparte (lista CAMP). Sin botón en la cabecera.
Publicar solo cuando Miguel diga "publica" o "súbelo".


## Formato vigente (31 dic 2026)
- Sin publicaciones incrustadas: tarjeta con foto, sumilla y "Ver más"; artículo propio con crédito y enlace al original (diccionario I en webgen/web.py, fotos en img/p/CLAVE.jpg).
- Secciones por tema (Eventos, Campañas y marketing, Premios), nunca por red social.
- Fuentes: LinkedIn, Instagram, TikTok, webs de empresas, organizadores y medios.
- Portada: 8 eventos (PORTADA).
