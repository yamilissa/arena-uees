# ARENA · Mapa y wireframes

Prototipo móvil estático para iOS y Android. La demostración futura se prevé en Expo Go con navegación mediante Expo Router. Los ejemplos simulan una futura configuración habilitada. Hoy las seis modalidades son candidatas sin verificar. Cada fila indica pantalla, controles en orden vertical, acción y estado alternativo.

## Pantallas
- P1 Acceso | Correo / Contraseña / Crear cuenta / Iniciar sesión | Entrar a P2 | Credenciales inválidas
- P2 Inicio | Buscar rival · P3 / Invitaciones · P5 / Ranking · P9 / Perfil · P10 / Gestión según rol · P11 | Ver invitación | Sin invitaciones
- P3 Catálogo | Fortnite · EA Sports FC / Rainbow Six Siege / Call of Duty / Rocket League · Clash Royale / Edición, modo y plataforma / Guardar selección | Buscar en P4 | Pendiente · no habilitado
- P4 Rivales | Rocket League · PC / Modo privado 1v1 / Rival A · 24 puntos de diferencia / Rival B · provisional / Bloquear o reportar | Elegir rival · P5 | Sin rivales compatibles
- P5 Desafío | Rival A · edición y reglas / Emisor · enviar o cancelar / Invitado · aceptar o rechazar / Pendiente de respuesta | Al aceptar · P6 | Ya no disponible
- P6 Sala | Participantes A y B / Edición y reglas fijadas / Estado · aceptado / Jugar fuera de ARENA / Al volver · sincronizar sala | Informar en P7 | Acceso restringido
- P7 Resultado | Ganador A o B / Empate o resultado incierto / Enviar mi reporte / Esperar al otro participante / Coincidencia · P9 | Discrepancia · P8 | Sin conexión · no enviado
- P8 Disputa | Motivo y estado / Adjuntar captura privada / Enviar a moderación / Consultar decisión | Volver a P7 | Acceso a fotos denegado
- P9 Ranking | Seleccionar juego / 1. Rival A / 2. Rival B / Mi Elo en este juego | Inicio · P2 | Aún no hay resultados
- P10 Perfil e historial | Alias y plataformas / Disponibilidad por juego / Filtrar mis partidas / Bloquear o reportar / Cerrar sesión · P1 | Guardar y volver · P2 | Alias ocupado
- P11 Gestión | Administración · revisar fuente / Verificar y activar · P3 / Moderación · abrir disputa / Motivar decisión / Resolver o anular · P7 | Volver a P2 | Permiso insuficiente

## Rutas
- Buscar rival | P1 P2 P3 P4 P5 P6 P7 P9
- Recibir invitación | P2 P5 P6
- Rechazar o cancelar | P5 P2
- Resolver discrepancia | P7 P8 P11 P7
- Cambiar disponibilidad | P2 P10 P2
- Consultar clasificación | P2 P9 P2
- Revisar configuración | P2 P11 P3

## Reglas de navegación
P5 solo abre la sala tras la aceptación. P8 remite el expediente a moderación sin conceder acceso a P11. Una anulación vuelve al detalle sin modificar Elo.
Cada aviso inferior muestra un estado alternativo. Durante la carga se indica «Cargando» y se evita el doble envío. Al volver del juego se valida la sesión antes de recuperar la sala.
