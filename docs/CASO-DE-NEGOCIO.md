# ARENA
UEES · Sistemas Inteligentes · Avance 1

## El problema de coordinar un duelo
ARENA es un emprendimiento digital de nombre provisional dirigido a jugadores adultos en Ecuador. La hipótesis es que, al organizar partidas por chat, dos personas pueden acordar un duelo sin saber si sus ediciones son compatibles ni cómo resolver un desacuerdo sobre el ganador. Se propone entrevistar a cinco jugadores sobre su última partida. Todavía no hay entrevistas ni demanda validada.

## De la invitación al resultado
La app para iOS y Android permitirá buscar rival, acordar reglas y consultar la sala. Se diseñará con React Native, Expo, TypeScript y Expo Router. Supabase aportará PostgreSQL, Auth, Realtime y Storage. La partida se juega fuera de ARENA. Si ambos reportan el mismo ganador, se actualiza la clasificación de ese juego una sola vez. Si discrepan, moderación revisa el caso y puede anularlo.

## Seis juegos desde el inicio
Fortnite, EA Sports FC, Rainbow Six Siege, Call of Duty, Rocket League y Clash Royale integran el catálogo. Cada modalidad 1v1 seguirá deshabilitada hasta verificar edición, reglas y compatibilidad entre plataformas. Participar será gratuito. Los puntos no se apuestan, transfieren ni canjean. No habrá pagos, depósitos, retiros ni premios económicos.

## Cómo se elige un rival
El recomendador descarta al propio jugador, perfiles bloqueados, rivales no disponibles y configuraciones incompatibles. Ordena por cercanía de puntuación Elo en el juego elegido y explica la diferencia. Los perfiles nuevos parten de 1000 puntos provisionales. Si nadie cumple los requisitos, se informa sin relajar los filtros.

## Modelo de ingresos
El MVP será gratuito. A futuro se evaluarán suscripciones opcionales para estadísticas avanzadas y personalización, patrocinios y servicios para comunidades. No se han validado ingresos.

## Objetivo del piloto
Al menos 70 % de confirmaciones bilaterales en 14 días
Se dividirán los desafíos aceptados en el piloto y confirmados por ambos jugadores antes del cierre entre todos los aceptados en ese periodo y se multiplicará por 100. Los casos resueltos por moderación no suman al numerador. Se usarán registros del servidor por juego y en total. Sin aceptaciones se informará «sin dato». La meta aún no se ha medido.

## Entrega
https://github.com/yamilissa/arena-uees   ·   Ver versión de entrega: avance-1
El estudiante eligió Expo Go para la demostración y entrega en iOS y Android. Solo se admitirán dependencias compatibles. La consigna escrita pide una captura de Google Play. Cualquier sustitución requiere confirmación docente.
