# Alcance y reglas del MVP

Catálogo de seis juegos desde el MVP; únicamente modalidades gratuitas 1v1. Configuraciones iniciales propuestas, no verificadas por edición ni probadas dentro de los juegos:

| Juego | Modalidad candidata | Confirmación antes de habilitar |
|---|---|---|
| Fortnite | Duelo creativo 1v1 | Isla, versión, reglas y compatibilidad |
| EA Sports FC (FIFA) | Amistoso 1v1 | Edición, generación de consola y juego cruzado |
| Rainbow Six Siege | Duelo personalizado 1v1 | Mapa, reglas, edición y plataformas |
| Call of Duty | Duelo privado 1v1 | Título/edición, modo, mapa y plataformas |
| Rocket League | Partida privada 1v1 | Reglas, región y compatibilidad |
| Clash Royale | Batalla amistosa 1v1 | Reglas, niveles y modalidad disponibles |

Todas las configuraciones empiezan como pendientes hasta verificar las reglas y condiciones oficiales; el prototipo representa opciones propuestas, no integraciones activas. Una modalidad no verificada no acepta desafíos en una futura implementación real. Evitar fragmentar la comunidad: una modalidad inicial por título, sin colas adicionales por defecto. Sin torneos por equipos, chat libre, integración con APIs de juegos, transferencias, pagos, apuestas, depósitos, retiros, premios canjeables o recompensas monetarias.

## Reglas transversales
- Cada perfil puede registrar varios juegos y plataformas compatibles. Rating y estadísticas por juego, nunca globales. Se excluyen bloqueos, incompatibilidad, indisponibilidad y el propio usuario.
- Una invitación fija un snapshot de la configuración (edición, modalidad, reglas y plataformas) para que cambios posteriores no alteren partidas aceptadas.
- Estados: pendiente → aceptado / rechazado / cancelado; aceptado → en revisión → confirmado / disputado; disputado → resuelto / anulado. Solo servidor autoriza transiciones. Confirmación bilateral o resolución autorizada aplica el ranking una sola vez. Un reporte aislado no cambia ranking.
- Evidencia privada, acceso a participantes y moderación. No publicar capturas con información de terceros sin autorización. Reportar, bloquear y moderar antes del piloto.
- Puntos de clasificación no se apuestan, compran, transfieren ni canjean. El MVP no procesa dinero.

## Decisiones propuestas para casos límite
El creador puede cancelar antes de la aceptación. El invitado acepta o rechaza. Al aceptar se vuelven a comprobar disponibilidad, bloqueos y configuración. Si dejó de ser válida se cancela sin sala. La sala es la vista del desafío aceptado. El primer reporte lo deja en revisión. Si falta el segundo, permanece pendiente de confirmación y sin cambio de Elo. Si alguien declara empate o no puede determinarse un ganador, se abre una disputa para resolver o anular. Una anulación no puntúa. Un bloqueo posterior impide nuevos desafíos y mantiene el acceso al trámite abierto. No se definen plazos automáticos todavía.


## Plataforma de coordinación y plataforma de juego
ARENA se usará desde Expo Go en iOS y Android. El jugador podrá utilizar PC, consola o móvil para la partida externa según el título y la configuración que se verifique. El sistema operativo del teléfono no determina la compatibilidad del juego. El catálogo y las reglas se comparten entre ambos clientes. Solo se contemplan dependencias compatibles con Expo Go en los dos sistemas.
