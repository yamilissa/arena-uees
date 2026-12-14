> **Archivo histórico.** La primera sesión se realizó con la hipótesis web anterior. La [revisión móvil](EXPO-GO.md) y docs/ recogen la decisión vigente.

# ARENA · Sesión independiente del Avance 1

**14 de diciembre de 2026, UTC.** Codex, agente delegado `sesion_independiente`. La invocación de `$mobile-app-builder` v1.0 fue explícita y la carga manual desde el proyecto. La sesión recibió el encargo y el contexto compartido. Primero se elaboró una propuesta a partir del descubrimiento y las restricciones del encargo. La consulta de los documentos de contraste se dejó para después de guardar esa propuesta.

## Encargo literal recibido

> Sesión independiente requerida por ARENA/PROMPT-CODEX.md, punto 1. Trabaja en ARENA. Carga explícitamente $mobile-app-builder v1 desde .agents/skills/mobile-app-builder/SKILL.md, sus dos referencias y su plantilla. Lee docs/DESCUBRIMIENTO.md y aplica solo etapas 1–3 a ese contexto. Guarda en evidencias/SESION.md tu salida independiente de descubrimiento, requisitos (15 historias con criterios Dado/Cuando/Entonces y prioridad), diseño con mapa, esquema de wireframes, datos y recomendador. Después contrasta con documentos originales, anota discrepancias, evidencia real de carga (comandos y hashes), prompt literal y bitácora. Sin aplicación, sin entrevistas inventadas, sin git ni otros cambios. Usa UTF-8. Devuelve resumen.

## Registro de carga

Lectura desde `ARENA` a las 01:03 UTC en PowerShell. Se enumeraron las rutas y se leyó el prompt. Este fue el comando de lectura completa y cálculo SHA-256 usado para la sesión.

```powershell
$s='.agents/skills/mobile-app-builder'; $f=@("$s/SKILL.md","$s/references/historias-y-criterios.md","$s/references/calidad-y-seguridad.md","$s/assets/plantilla-bitacora.md","docs/DESCUBRIMIENTO.md"); foreach($p in $f){$b=[IO.File]::ReadAllBytes((Resolve-Path $p)); $e=[Text.Encoding]::GetEncoding(1252); try{$e=[Text.UTF8Encoding]::new($false,$true); $null=$e.GetString($b)}catch{$e=[Text.Encoding]::GetEncoding(1252)}; "$p $($e.WebName) $((Get-FileHash $p).Hash)"; $e.GetString($b)}; Get-Date -AsUTC -Format o
```

| Archivo en orden de lectura | SHA-256 inicial |
|---|---|
| SKILL.md | E7F983044951AD9C8C8971D5EDD28E7A97B402BAEAEFEC6953834562B879C0FD |
| historias-y-criterios.md | B9F9D5EA33A1F22611FF95DAAEB6E4347F65EEBCFAD5CE06E7B9D36987DF32A7 |
| calidad-y-seguridad.md | 312B77E471A40561D99A8072ADE75E24F965B661B0924E59B33A1A9311563091 |
| plantilla-bitacora.md | 6D72234219EF4593B162326C58889E7D0E21B7683437621ACBCF9E1DE2107DE9 |
| DESCUBRIMIENTO.md | FBC900C956441EC60854E3AB2227A71BBE13F13A9CE43DED0B9C5FF48C8E0C74 |

Los cinco archivos se decodificaron como UTF-8, con distorsión de caracteres en la salida de la consola. La segunda lectura directa de los bytes descartó corrupción de los archivos. Estas huellas identifican la lectura inicial, anterior a posibles correcciones del equipo. La guía se aplicó delimitando las etapas, la primera referencia estructuró criterios y trazabilidad, la segunda guio permisos y casos alternativos, y la plantilla se usó en la bitácora final.

## 1. Descubrimiento y caso de negocio

**Encargo confirmado.** ARENA es el nombre provisional de una PWA para Ecuador. Coordina encuentros gratuitos 1v1 en Fortnite, EA Sports FC, Rainbow Six Siege, Call of Duty, Rocket League y Clash Royale. Cada partida ocurre en el juego correspondiente. Los puntos solo sirven para clasificar dentro de cada título. No se apuestan, transfieren ni canjean. Se excluyen dinero, pagos, depósitos, retiros, premios económicos e integración automática con los juegos.

**Hipótesis.** Un adulto que busca rival en varios chats puede perder tiempo aclarando plataforma, versión y reglas, y quedar sin acuerdo sobre el resultado. Una ficha común, rivales compatibles y dos reportes independientes permitirían terminar más encuentros con acuerdo. Los chats son la alternativa actual por investigar. Triumph figura como inspiración, sin comparación comercial comprobada.

**Validación propuesta.** Con consentimiento, observar cómo cinco adultos de distintos juegos encuentran rival y acuerdan el resultado. Registrar tiempos y obstáculos sin identificadores. Comparar después con el mismo recorrido en un piloto. No hay entrevistas, línea base, ingresos ni demanda observada. Se podrían explorar estadísticas opcionales de pago, patrocinios o servicios para comunidades fuera del MVP.

**Indicador.** El objetivo propuesto en descubrimiento es alcanzar al menos el 70 %. En 14 días, contar una vez cada desafío aceptado en la ventana. Dividir los que además reciban dos reportes concordantes antes del cierre del piloto entre todos los aceptados en esa ventana y multiplicar por 100. Excluir resoluciones administrativas del numerador. Si nadie acepta, indicar «sin dato». Desglosar por juego, pendientes y disputas a partir de eventos con fecha del servidor. Los últimos aceptados tendrán menos tiempo para completar el flujo.

**Responsabilidad y cierre.** El estudiante revisa el alcance y consulta al docente por la evidencia web que sustituiría la captura de Google Play. Falta confirmar equipo, moderación, permisos, modalidades, compatibilidad y costos futuros. El presupuesto adicional propuesto es USD 0. El cierre documental exige problema y meta explícitos, criterios verificables y una ruta revisable de acceso a resultado.

## 2. Requisitos independientes

Must identifica lo imprescindible y Should una mejora prioritaria. Los códigos S son locales a esta sesión. Cada criterio es una prueba prevista con datos ficticios. Los códigos P identifican las vistas del diseño.

| ID y prioridad | Historia | Prueba prevista | Vista y dato |
|---|---|---|---|
| S01 Must | Como visitante quiero crear una cuenta para identificarme. | Dado un correo nuevo, Cuando envío datos válidos, Entonces se crea una sola cuenta. Un reintento no la duplica. | P1 Cuenta |
| S02 Must | Como jugador quiero iniciar sesión para recuperar mis encuentros. | Dado un perfil activo, Cuando ingreso credenciales válidas, Entonces veo mi inicio. Con credenciales erróneas se deniega la sesión. | P1 Cuenta |
| S03 Must | Como jugador quiero configurar cada juego para buscar rivales compatibles. | Dado un título, Cuando guardo edición, plataforma y nivel, Entonces se conserva esa combinación sin alterar otros títulos. | P2 PerfilJuego |
| S04 Must | Como jugador quiero explorar retos para elegir uno viable. | Dado un perfil, Cuando filtro por título y horario, Entonces solo veo retos abiertos compatibles o una lista vacía. | P3 Reto |
| S05 Must | Como anfitrión quiero crear un reto para acordar las condiciones. | Dado un modo habilitado, Cuando envío reglas y hora futura, Entonces aparece abierto. Un modo pendiente queda bloqueado. | P4 Reto |
| S06 Must | Como jugador quiero recomendaciones para reducir la búsqueda. | Dado un perfil completo, Cuando solicito sugerencias, Entonces veo hasta tres retos con razones. Sin candidatos se ofrecen filtros. | P3 Sugerencia |
| S07 Must | Como rival quiero aceptar para reservar mi lugar. | Dado un reto ajeno abierto, Cuando dos usuarios compatibles aceptan a la vez, Entonces solo uno obtiene la plaza. El creador no puede aceptarlo. | P4 Reto |
| S08 Should | Como anfitrión quiero cancelar mi oferta para evitar ausencias. | Dado mi reto abierto, Cuando lo cancelo, Entonces deja de ofrecerse. Si ya fue aceptado se rechaza la cancelación unilateral. | P4 Reto |
| S09 Must | Como participante quiero consultar la sala para jugar fuera de ARENA. | Dado un reto aceptado, Cuando entro, Entonces veo rival, reglas y hora fijadas. Un tercero no accede. | P5 Sala |
| S10 Must | Como participante quiero declarar el resultado para dejar constancia. | Dado un encuentro activo, Cuando reporto el ganador, Entonces se guarda mi declaración y se espera la otra. Un reintento idéntico no agrega registros. | P6 Reporte |
| S11 Must | Como participante quiero que se confirme el acuerdo para recibir la clasificación correcta. | Dado un reporte, Cuando coincide el segundo, Entonces se cierra el reto y se registra la puntuación una sola vez. | P6 Movimiento |
| S12 Must | Como participante quiero revisión cuando hay desacuerdo para evitar puntos incorrectos. | Dado un primer ganador declarado, Cuando se declara otro, Entonces se abre una disputa sin otorgar puntos. | P7 Disputa |
| S13 Must | Como moderador quiero resolver el caso para cerrar el encuentro. | Dado un caso abierto, Cuando documento una decisión, Entonces se registra el motivo y se aplica el fallo una vez. Un jugador sin rol no puede resolver. | P7 Decisión |
| S14 Must | Como jugador quiero consultar mi clasificación para comparar resultados del mismo juego. | Dado un título seleccionado, Cuando consulto la tabla, Entonces veo solo alias y puntos de ese título. | P8 Movimiento |
| S15 Should | Como jugador quiero consultar mi historial para localizar pendientes. | Dado un encuentro propio, Cuando vuelvo a iniciar sesión, Entonces recupero su estado. No puedo consultar el historial privado ajeno. | P8 Reto |

**Condiciones transversales.** El servidor valida sesión, propiedad, rol y estado en cada cambio. El navegador no calcula puntos ni contiene secretos. Persistir los registros en base de datos y recuperar el último estado al reconectar. Separar correo privado y alias visible. Definir retención antes de recopilar evidencias. Prever teclado, foco visible, etiquetas legibles, mensajes en texto y controles táctiles desde 360 px. Son requisitos pendientes de validación.

## 3. Diseño independiente

**Elección propuesta.** Una PWA en TypeScript con API y base relacional permite compartir una interfaz entre móvil y escritorio y proteger el último cupo con una transacción. Una aplicación nativa exigiría distribuir versiones adicionales. Un diseño solo local impediría arbitrar dos aceptaciones concurrentes. Ningún servicio se contrató.

### Mapa y wireframes estáticos

Desde P1 se pasa a P2 y P3. P3 abre P4 para crear o aceptar. Tras la aceptación, P5 conduce a la partida externa y el usuario vuelve a P6. El acuerdo conduce a P8 y el desacuerdo a P7, desde donde la resolución actualiza P8. P8 permite volver a P5 si hay un encuentro activo. El moderador entra a P7 desde su bandeja restringida.

| Vista | Arriba | Centro | Acción inferior y alternativa |
|---|---|---|---|
| P1 Acceso | ARENA | Correo y clave | Entrar o registrarse, error general |
| P2 Perfil | Alias | Título, edición, plataforma, nivel | Guardar o completar faltantes |
| P3 Explorar | Filtros y horario | Tarjetas con motivo | Ver reto o crear si no hay oferta |
| P4 Condiciones | Título y modo | Reglas, hora y plaza | Publicar, aceptar o cancelar según rol. Refrescar si se ocupó |
| P5 Sala | Estado | Alias, reglas, hora | Reportar al volver del juego |
| P6 Resultado | Encuentro | Selección de ganador | Confirmar y esperar o ver disputa |
| P7 Revisión | Estado de caso | Declaraciones y motivo según permiso | Consultar o resolver según rol |
| P8 Actividad | Selector de título | Clasificación e historial en pestañas | Abrir detalle o buscar primer reto |

En todas las vistas se reserva una zona para «Cargando», «Sin datos» y «No se pudo cargar». Tras un fallo de escritura se consulta el estado antes de reintentar.

### Datos, permisos y recomendación

Una Cuenta tiene varios PerfilJuego. Cada Reto pertenece a un creador y a una configuración de juego versionada, recibe como máximo un rival y genera una Sala. La Sala admite un Reporte por participante y como máximo una Disputa con su Decisión. Movimiento se identifica por reto y jugador, incluye título y variación, y permite reconstruir la clasificación. Sugerencia vincula perfil, reto, fecha y aceptación atribuible. El servicio de encuentros reserva la plaza y congela condiciones. El de resultados compara reportes y registra estado y movimientos en una transacción. Solo el moderador autorizado decide disputas y queda registro de su intervención.

**Regla propuesta por título.** Cada uno de los seis juegos tiene un catálogo separado de ediciones, modalidades candidatas, compatibilidad de plataformas y niveles. Hasta validar una combinación queda deshabilitada. Se excluyen retos propios, ocupados, incompatibles o sin horario común. En cada título se ordenan los demás por menor diferencia de nivel dentro de su escala y luego por antigüedad. Mostrar hasta tres con razones como «misma edición, horario compatible y nivel cercano». Sin historial usar nivel declarado. Sin nivel, usar antigüedad entre compatibles e indicar la limitación. Sin configuración válida explicar el bloqueo. No se genera contenido con IA en esta función. Medir durante el piloto el porcentaje de pares jugador-reto mostrados que se aceptan desde la sugerencia, sin contar duplicados. Sin exposiciones, informar «sin dato».

**Recorrido revisado sobre el papel.** S01–S07 cubren acceso, selección y reserva. S08 ofrece salida antes de reservar. S09–S11 llevan a confirmación y S12–S13 tratan desacuerdos. S14–S15 permiten consultar el resultado. Faltan decisiones sobre empates, ausencias y plazos. Aquí termina la etapa 3.


## Contraste posterior con los originales

El primer borrador se guardó a las 01:04:30 UTC antes de leer las fuentes de comparación. En el texto anterior se corrigieron después dos observaciones de codificación. Para comprobarlas se ejecutó desde ARENA lo siguiente.

```powershell
node -e "for (const p of process.argv.slice(1)){const b=require('fs').readFileSync(p),s=b.toString('utf8'); console.log(p,require('crypto').createHash('sha256').update(b).digest('hex'),s.includes('\ufffd'),s.includes('≥70%'))}" .agents/skills/mobile-app-builder/SKILL.md .agents/skills/mobile-app-builder/references/historias-y-criterios.md .agents/skills/mobile-app-builder/references/calidad-y-seguridad.md .agents/skills/mobile-app-builder/assets/plantilla-bitacora.md docs/DESCUBRIMIENTO.md
```

Coincidieron las cinco huellas, ningún archivo contenía U+FFFD y el descubrimiento sí contenía «≥70%». La pérdida del signo se limitaba a la consola.

**Dictamen.** La propuesta S01–S15 constituye evidencia del ejercicio independiente. Para la entrega prevalecen las HU y las vistas de los documentos del proyecto. No deben sumarse ambos conjuntos. El problema, el indicador y las exclusiones coinciden con el caso de negocio.

| Fuente consultada | Diferencia detectada | Decisión recomendada para ARENA |
|---|---|---|
| docs/ALCANCE-Y-REGLAS.md | S04–S08 suponen ofertas abiertas y competencia por una plaza. El original invita a una persona y congela las reglas al invitar. | Conservar la invitación directa. Solo el destinatario puede aceptar o rechazar. Comprobar aceptación duplicada y respuesta de terceros. |
| docs/HISTORIAS-DE-USUARIO.md | Las 15 HU originales son Must. La sesión separó registro e ingreso, añadió cancelación y dejó historial en Should. Omitió historias específicas de disponibilidad, evidencia privada, bloqueo, denuncia y administración. | Conservar HU-01 a HU-15, en particular HU-04, HU-10, HU-14 y HU-15. Incorporar condiciones negativas por fila. |
| docs/ARQUITECTURA.md | S06 propone nivel declarado y antigüedad. El original recomienda personas por distancia Elo, con desempate por ID. | Mantener Elo inicial 1000 por juego y estado provisional durante las primeras cinco partidas. Excluir bloqueos en ambos sentidos. Medir aceptaciones atribuibles a sugerencias solo si se registra su exposición. |
| docs/ARQUITECTURA.md | La propuesta usa un movimiento por participante. El original guarda un evento por desafío. | Un evento único debe contener los valores anteriores y posteriores de ambos jugadores. Una anulación no otorga puntos. Mantener servidor y almacenamiento privado previstos. |
| prototipo/FUENTE-WIREFRAMES.md | Ocho vistas agrupadas frente a once. En el original P5 muestra aceptar y rechazar incluso en la ruta del emisor. P11 agrupa dos roles. | Conservar las once vistas. Separar acciones del emisor y del invitado en P5, y restringir controles de P11 según rol. Mostrar bloqueo y denuncia donde lo indica HU-14. |
| docs/REQUISITOS-NO-FUNCIONALES.md | El original especifica más tamaños, contraste, desconexión y rendimiento. | Mantener esos objetivos como requisitos futuros. No afirmar resultados ni conformidad. |
| docs/CASO-DE-NEGOCIO.md | El indicador coincide. La modalidad web aún requiere aclarar la evidencia académica. | Conservar el mínimo del 70 % en 14 días. Mantener pendiente la consulta al docente. |

**Aplicación del filtro por título tras el contraste.** La propuesta común de Elo solo opera tras verificar por separado cada configuración. Para Fortnite queda pendiente la isla del duelo creativo. Para EA Sports FC, la edición y generación del amistoso. Para Rainbow Six Siege, el mapa y las reglas del duelo personalizado. Para Call of Duty, el título y el modo privado. Para Rocket League, la región y las reglas de la partida privada. Para Clash Royale, los niveles de la batalla amistosa. En todos los casos falta comprobar edición, plataformas compatibles y permisos. Ninguna modalidad se da por habilitada.

## Bitácora de esta sesión

| Fecha UTC | Agente / sesión | Etapa | Prompt exacto o referencia | Resultado real | Revisión, error o corrección | Evidencia / estado |
|---|---|---|---|---|---|---|
| 2026-12-14 | Codex / sesion_independiente | 1 | Encargo literal de este archivo | Carga manual y síntesis de negocio | Verificación de la meta con lectura directa | Cinco huellas y apartado 1 |
| 2026-12-14 | Codex / sesion_independiente | 2 | Mismo encargo | 15 historias y criterios previstos | Detectadas diferencias de prioridad y cobertura | Apartado 2, propuesta independiente |
| 2026-12-14 | Codex / sesion_independiente | 3 | Mismo encargo | Mapa, ocho vistas, permisos, datos y recomendador | Contrastados seis documentos fuente y comunicadas diferencias al coordinador | Apartado 3 y dictamen |

Costos de uso no medidos. Sin compras, entrevistas, implementación, pruebas de producto ni publicación. Esta sesión revisó las fuentes de texto. La revisión visual de PDF corresponde al trabajo de integración.
