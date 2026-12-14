# Arquitectura — propuesta v1 multijuego

## Aplicación móvil y servicios propuestos
React Native con Expo y TypeScript permitirá compartir la lógica entre iOS y Android. Expo Router organizará las once pantallas por rutas. La entrega y la demostración previstas por el estudiante usarán Expo Go. La compatibilidad en ambos sistemas se exige desde el diseño y queda por comprobar en dispositivos.

Supabase será el backend. PostgreSQL conservará los datos y usará restricciones únicas y transacciones para coordinar a dos usuarios. Supabase Auth gestionará identidad y sesión. Realtime notificará cambios autorizados en invitaciones, salas y disputas. Storage almacenará las capturas en un contenedor privado. Las funciones del servidor comprobarán participantes y roles, decidirán las transiciones y actualizarán el Elo de ambos usuarios de forma atómica. Las políticas por fila (RLS) limitarán las lecturas y escrituras. El cliente no decidirá el ganador ni el cambio de clasificación.

## Rutas previstas con Expo Router

| Vista | Ruta | Entrada y salida |
|---|---|---|
| P1 Acceso | /acceso | Pública. Tras autenticarse se abre P2. |
| P2 Inicio | /inicio | Sesión activa. Muestra invitaciones, catálogo, ranking y perfil. |
| P3 Catálogo | /juegos | Guarda selección. Solo permite pasar a P4 con configuración verificada y activa. |
| P4 Rivales | /rivales/[configId] | Comprueba elegibilidad y permite elegir rival para P5. |
| P5 Desafío | /desafio/[id] | Emisor e invitado ven acciones distintas. La aceptación habilita P6. |
| P6 Sala | /sala/[id] | Participantes y moderación autorizada. Al regresar del juego se recupera el estado. |
| P7 Resultado | /resultado/[id] | Solo participantes reportan. Coincidencia a P9 y discrepancia a P8. |
| P8 Disputa | /disputa/[id] | Participantes consultan el caso y aportan evidencia. La decisión se refleja en P7. |
| P9 Ranking | /ranking/[juegoId] | Filtra por juego y vuelve a P2. |
| P10 Perfil | /perfil | Historial propio. Salir limpia la navegación privada y vuelve a P1. |
| P11 Gestión | /gestion | Moderación resuelve casos. Administración valida configuraciones. |

P5 usa un identificador de borrador local antes de enviar y el del desafío persistido después. Los parámetros sirven para localizar registros. El servidor autoriza cada acceso. Ante una sesión vencida se solicita acceso en P1. Si falta el rol, se deniega la ruta y se vuelve a P2. Al recuperar conexión o volver del segundo plano, consultar el estado en PostgreSQL tras restablecer la escucha y reconciliar eventos por identificador. Evitar reenvíos si ya existe un reporte.

## Modelo de datos conceptual
| Entidad | Campos principales | Acceso / relación |
|---|---|---|
| user_roles | user_id, role | servidor asigna privilegios, sin autoasignación |
| config_audit | config_id, actor_id, source, verified_at, decision | administración registra fuente y versión |
| profiles | user_id, alias único, created_at | auth 1:1; público mínimo, edición propia |
| games | id, name, active | catálogo; escritura admin |
| game_configs | id, game_id, edition, mode, compatibility_group, rules, active, verified_at | muchos por juego; admin valida y activa |
| player_games | user_id, game_id, config_id, platform, available | combinaciones del jugador; edición propia |
| ratings | user_id, game_id, rating, matches | único por usuario/juego; servidor escribe |
| challenges | id, game_id, config_id, creator_id, opponent_id, rules_snapshot, status, accepted_at, confirmed_at, resolved_at | participantes y moderación |
| result_reports | id, challenge_id, reporter_id, outcome, winner_id opcional | único desafío/reportante; participantes y moderación |
| disputes | id, challenge_id, status, decision, reason, winner_id opcional, moderator_id, resolved_at | una por desafío; moderador resuelve |
| evidence | id, dispute_id, uploader_id, storage_path | bucket privado; acceso autorizado |
| rating_events | challenge_id único, game_id, old/new ratings, applied_at | servidor; aplicación idempotente |
| blocks | blocker_id, blocked_id | propios; exclusión bilateral |
| reports | reporter_id, subject_id, reason, status | reportante/moderación |

## Función inteligente: matchmaking explicable
Propuesta algorítmica, no LLM. Filtrar candidatos disponibles para la misma configuración o grupo explícitamente compatible (juego, edición, plataforma, modalidad), excluyendo solicitante y bloqueos. Rating Elo separado por usuario y juego, inicial 1000; marcar provisional hasta completar cinco partidas (umbral propuesto). Orden por distancia absoluta de rating y desempate estable por ID. Mostrar razón de recomendación y estado provisional, sin prometer igualdad; si no hay candidatos, mostrar estado vacío. Historial del juego alimenta Elo, no se usan atributos sensibles. Para resultado válido 1v1: E = 1/(1+10^((Rival-Propio)/400)); Rnuevo = R + 32*(S-E), S=1 victoria, 0 derrota; actualizar ambos ratings del juego atómicamente una sola vez. Un empate pasa a revisión sin efecto inmediato. Pruebas futuras: exclusión cruzada entre juegos/ediciones, disponibilidad, bloqueos, ranking independiente, idempotencia y ausencia de candidatos. Confirmar con docente si exige un modelo entrenado: el recomendador es algorítmico, no IA generativa.

## Seguridad y privacidad
RLS por actor; acceso a evidencia mediante URL temporal autorizada, MIME y tamaño validados, eliminación de metadatos innecesarios; límites de frecuencia; secretos en servidor; evitar copias locales de capturas y retirar datos privados al cerrar sesión. Moderación, bloqueo, registro de decisiones y no exposición de terceros. Adultos en piloto, datos ficticios para pruebas, consentimiento para validación real. Política de privacidad y condiciones de uso futuras. Revisar reglas y licencias de juegos antes del piloto. No afirmar afiliación ni cumplimiento regulatorio verificado.

## Trazabilidad
P1 Acceso, P2 Inicio, P3 Catálogo, P4 Rivales, P5 Desafío, P6 Sala, P7 Resultado, P8 Disputa, P9 Ranking, P10 Perfil e historial, P11 Gestión. Mapa y wireframes en prototipo/. Son estáticos, no una app funcional.

## Cómo evaluar las recomendaciones
En cada uno de los seis títulos se usa el mismo procedimiento sobre datos separados. Las combinaciones compatibles deben constar explícitamente en la configuración, sin inferir juego cruzado por el nombre. La clave compuesta de configuración y juego evita mezclar títulos. El servidor calcula ambos valores con las puntuaciones previas. Si falta historial, muestra «Provisional» y parte de 1000. Una explicación ilustrativa sería «Misma modalidad y plataforma compatible. Diferencia de 24 puntos en este juego». El cálculo no garantiza partidas equilibradas.

Métrica propuesta por título durante los 14 días del piloto: invitaciones recomendadas aceptadas antes del cierre / invitaciones enviadas desde recomendaciones durante el piloto × 100. Sin envíos se informa «sin dato». Registrar en challenges el origen y la fecha de envío, sin datos sensibles adicionales. Esta tasa mide aceptación, no equilibrio. Revisar también la distribución de diferencias Elo y el volumen provisional. No hay mediciones.

## Decisión de plataforma y dependencias
El cliente compartido de Expo Go facilita la demostración académica en ambos sistemas. Una compilación nativa personalizada permitiría módulos adicionales, pero quedaría fuera de esta entrega. No se han elegido versiones ni instalado paquetes. Antes de construir se comprobarán el SDK admitido por ambos clientes y las dependencias directas y transitivas.

| Necesidad | Decisión de diseño | Verificación pendiente en iOS y Android |
|---|---|---|
| Navegación | Expo Router y módulos admitidos por el SDK | Apertura, regreso, sesión vencida y rutas de rol |
| Datos y sesión | Cliente JavaScript de Supabase y persistencia compatible con Expo Go | Reinicio, renovación de sesión, desconexión y cierre |
| Capturas | Evaluar expo-image-picker con la versión del SDK elegida | Permiso denegado, cancelación, archivo permitido y carga privada |
| Actualización de salas | Realtime con consulta al servidor al reanudar | Dos dispositivos, desconexión y evento repetido |

Solo se admitirán dependencias compatibles con Expo Go en los dos sistemas. Si un paquete exige código nativo externo al cliente, elegir una alternativa compatible. Sin alternativa, registrar la limitación antes de cambiar el alcance. No se creó el backend ni se contrató infraestructura.

Referencias técnicas: [Expo y bibliotecas](https://docs.expo.dev/workflow/using-libraries/), [Expo Router](https://docs.expo.dev/router/introduction/) y [Supabase para Expo](https://supabase.com/docs/guides/getting-started/tutorials/with-expo-react-native).
