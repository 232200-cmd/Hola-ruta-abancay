# Hola Ruta Abancay

Prototipo de asistente de voz para taxistas de Abancay. Descarga [Hola-Ruta-Abancay.apk](https://github.com/232200-cmd/Hola-ruta-abancay/raw/refs/heads/main/Hola-Ruta-Abancay.apk) e instálalo en un teléfono con Android 8 o posterior. Abre la app, concede los permisos de micrófono y ubicación, y di «Hola Ruta, llévame al Mercado Central».

La app marca la ruta y lee la distancia y el tiempo estimado. Toca **Iniciar ruta** o di «Hola Ruta, inicia la ruta» para abrir Google Maps con el destino. Mantén la app abierta durante la prueba. Las estimaciones se calculan sin datos de tráfico en vivo.

La versión 0.4 incluye [un índice de 307 nombres de vías](datos/) de Abancay y sus alrededores. Prueba «Hola Ruta, llévame al jirón Dos de Mayo» o «Hola Ruta, llévame a la avenida Veintiocho de Julio».

La versión 0.5 permite pedir un destino por referencia. Prueba «Hola Ruta, llévame al cruce de la avenida Enrique Pélach con el jirón Andahuaylas» o «Hola Ruta, llévame a la avenida Enrique Pélach cerca del Mercado Central».

La versión 0.6 incorpora una tarjeta de viaje con distancia y tiempo, modo nocturno y favoritos locales. Di «Hola Ruta, cambia el destino a la Plaza de Armas» para corregirlo. Con una ruta lista, di «Hola Ruta, guarda este destino como mi paradero» y luego «Hola Ruta, llévame a mi paradero».

La versión 0.7 compara las rutas alternativas y recomienda la de menor tiempo estimado. Para activar la consulta de tráfico con TomTom, sigue la [guía del servidor](traffic/README.md). Si el servicio aún no está configurado, la app indica que los tiempos son estimaciones sin tráfico en vivo.
