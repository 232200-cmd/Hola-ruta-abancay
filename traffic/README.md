# Tráfico de Hola Ruta

Este servicio consulta TomTom Routing con tráfico activado y solicita hasta dos rutas alternativas. Devuelve las duraciones y geometrías a Hola Ruta. La app ordena por duración cuando el conductor pide la ruta más rápida. El cálculo normal de OSRM sigue disponible si falla la consulta de tráfico.

## Activar una prueba

1. Habilita Routing API en una cuenta de TomTom y crea su clave.
2. En el servidor, configura `TOMTOM_API_KEY` con esa clave y `HOLA_RUTA_TOKEN` con un código de acceso aleatorio. Guarda ambos como secretos del alojamiento.
3. Ejecuta `python3 traffic/server.py` con Python 3. Configura `PORT` según el alojamiento. El servicio escucha por defecto en `127.0.0.1:8080`. Publica **solo** el endpoint mediante un proxy HTTPS. Si el alojamiento necesita escuchar en otra interfaz, define `HOLA_RUTA_BIND`. Configura límites de uso en el alojamiento y en el proveedor antes de abrir la prueba a más conductores.
4. En Android, abre **Tráfico** e introduce la URL HTTPS completa de `/routes` y el código de acceso. Configura el código de Hola Ruta en el celular y la clave de TomTom únicamente en el servidor.

La consulta envía las coordenadas del origen y del destino a ese servidor y a TomTom. El adaptador evita registrar URLs. Revisa que el proxy HTTPS tampoco registre las coordenadas ni el encabezado de autorización.

## Comprobar en Abancay

Prueba trayectos al Mercado Central, al Hospital Regional y al Terminal a distintas horas. Verifica que el origen y el destino sean correctos y compara los tiempos previstos con los tiempos de llegada. Que una respuesta tenga cero segundos de demora, o devuelva una sola ruta, no demuestra que todas las calles de esa zona tengan datos de tráfico. La app abre Google Maps al iniciar la navegación y Google Maps recalcula el trayecto que guía.

[Documentación de TomTom Routing](https://developer.tomtom.com/routing-api/documentation/tomtom-maps/calculate-route)
