# Bitácora de IA — ARENA

| Fecha | Instrucción real | Resultado | Decisión / corrección |
|---|---|---|---|
| 02 dic 2026 | «es suficiente con que sea una web app no tengo que subirla a ningun servicio como google play o app store... que opinas de hacer Arena?» | Propuesta de PWA y competencias. | Se adaptó plataforma a web; consigna escrita sigue exigiendo tiendas. |
| 07 dic 2026 | «bueno como ya definimos la idea siguiente entrega» + consigna | Skill v1, caso inicial Fortnite, 13 historias y prototipo. | Se delimitó MVP gratuito, sin dinero, nombre provisional y meta medible. |
| 08 dic 2026 | «lo cerramos solo a fortnite yo creo que es bueno implementar varios juegos directamente en el mvp... r6, fifa, cod» | Propuesta de seis juegos y motor común. | Se corrigió el alcance monojuego; se añadieron catálogo, reglas por configuración y ranking independiente. |
| 08 dic 2026 | «dale dame el zip entonces y repite el paso a paso ahora si con todos los nuevos docuementos» | Actualización del PDF, descubrimiento, requisitos, arquitectura y wireframes; se conservó skill genérico. | Se distinguieron modalidades candidatas de las verificadas, y se excluyeron apuestas de puntos y dinero; se dejó la validación real pendiente. |

Agente: ChatGPT. Aplicación guiada de etapas 1–3, no activación independiente comprobada. No se han realizado entrevistas ni pruebas funcionales. No se contrataron servicios nuevos; consumo de suscripciones no medido. Presupuesto adicional propuesto: USD 0.

## Sesión de integración · 13 de diciembre de 2026, Guayaquil
Las entradas históricas anteriores contienen extractos del material recibido. El pedido de esta sesión se reproduce íntegro y se complementa con [las instrucciones originales archivadas](evidencias/PROMPT-INICIAL.txt).

> Lee el archivo PROMPT-CODEX.md ubicado en la raíz de este proyecto y ejecuta todas sus instrucciones.
>
> Completa exclusivamente el Avance 1 de ARENA para la asignatura Sistemas Inteligentes de la UEES.
>
> Todos los documentos ya están actualizados al concepto multijuego. Revisa su coherencia, instala y aplica realmente el skill mobile-app-builder v1, conserva evidencia de su uso, realiza las correcciones necesarias y prepara el repositorio de GitHub.
>
> Utiliza los skills y herramientas disponibles cuando aporten valor al proyecto.
>
> No desarrolles todavía la aplicación funcional, no reduzcas el alcance a Fortnite y no inventes resultados, entrevistas ni evidencias.
>
> Solicita mi intervención únicamente ante un bloqueo real o cuando necesites autorización para crear el repositorio remoto.
>
> El objetivo es dejar el Avance 1 listo para entregar conforme a la rúbrica del profesor.

| Fecha | Agente / sesión | Etapa | Prompt o referencia | Resultado real | Revisión o corrección | Evidencia |
|---|---|---|---|---|---|---|
| 13 dic | Codex | 1 | Pedido anterior y PROMPT-CODEX.md | Comparación de copias y lectura de consigna original | Separar el problema hipotético y la meta del piloto de los datos observados | docs/DESCUBRIMIENTO.md |
| 13 dic | Codex independiente | 1–3 | [Encargo literal](evidencias/SESION.md) | 15 historias y 8 vistas alternativas | Conservar las invitaciones, 11 pantallas y Elo por título | evidencias/USO-DEL-SKILL.md |
| 13 dic | Codex | 2–3 | Puntos 2 y 3 | Dos PDF regenerados, 15 criterios trazables y siete rutas | Distinguir emisor de invitado, controlar activación y resolver discrepancias sin duplicar puntos | docs/ y prototipo/ |
| 13 dic | Codex | Entrega académica | Puntos 4–7 | Git local y remoto privado creado en el propietario autorizado | La integración y el navegador usaban cuentas distintas. Se verificó el propietario antes de crear el repositorio. | README.md y enlace en PDF |

Autorizaciones literales para la creación: «Sí, crear el repositorio privado» y, al resolver la diferencia de cuentas, «Sí, usar yamilissa/arena-uees». No se ha solicitado acceso para terceros. Las etapas 4–6 del skill no se ejecutaron. Ningún servicio contratado, consumo no medido. La autorización del repositorio vacío no cubre el commit ni la etiqueta.


## Revisión móvil · 13 de diciembre de 2026, Guayaquil
El requisito de Expo Go reemplaza la propuesta web en todos los documentos vigentes. Las entradas anteriores permanecen como historial.

### Instrucción del estudiante
```text
ACTUALIZACIÓN IMPORTANTE DEL PROYECTO ARENA

El alcance del proyecto ha cambiado: ARENA ya no será una web app PWA. Será una aplicación móvil multiplataforma desarrollada con React Native y Expo, compatible con Expo Go para su demostración y entrega académica.

Actualiza todos los documentos del Avance 1 para reflejar esta decisión:

- React Native + Expo + TypeScript.
- Expo Router para la navegación.
- Supabase como backend.
- PostgreSQL como base de datos.
- Supabase Auth, Realtime y Storage.
- Compatibilidad con Expo Go en iOS y Android.
- Utilizar únicamente dependencias compatibles con Expo Go durante el MVP.

Mantén los seis videojuegos, las historias de usuario, las funcionalidades, el modelo de negocio y el alcance multijuego previamente definido.

Conserva el skill genérico y reutilizable, pero fortalece sus instrucciones para desarrollar aplicaciones móviles mediante Expo.

Actualiza el PDF del caso de negocio, la arquitectura, los requisitos, el README, el prototipo cuando corresponda y la bitácora de IA.

Según la nueva indicación del estudiante, la entrega se realizará mediante Expo Go. La consigna escrita todavía menciona Google Play, por lo que debes documentar esta adaptación sin inventar autorizaciones ni evidencias de publicación.

Continúa trabajando exclusivamente en el Avance 1. Todavía no desarrolles la aplicación funcional.

Si ya existe la etiqueta avance-1, no la sobrescribas sin autorización.
```

| Fecha | Agente / sesión | Etapa | Prompt | Resultado | Corrección y límite | Evidencia |
|---|---|---|---|---|---|---|
| 13 dic | Codex | 1 | Actualización anterior | Catálogo y negocio conservados | Separar el teléfono de coordinación de la plataforma de juego | Descubrimiento y alcance |
| 13 dic | Codex / revision_expo | 1–3 | [Encargo íntegro](evidencias/EXPO-GO.md) | Revisión con v1.1 | Añadir reanudación segura de sala a HU-07 y HU-08 | Historias y RNF-09 |
| 13 dic | Codex | 3 | Actualización anterior | Rutas de Expo Router y servicios de Supabase, PDF de una página y prototipo de cuatro | Revisar permisos al adjuntar capturas y al regresar. Compatibilidad por verificar en ambos sistemas | Arquitectura y PDF regenerados |

La revisión se limitó al diseño. No se instaló un proyecto Expo, no se ejecutaron pruebas móviles ni se publicó una app. La demostración mediante Expo Go es la decisión del estudiante. Sigue pendiente la confirmación docente sobre Google Play. No se creó ni movió ninguna etiqueta.


## Cierre del Avance 1 · 14 de diciembre de 2026

### Instrucción del estudiante
> Apruebo la versión actualizada del Avance 1 de ARENA.
>
> Completa los siguientes pasos:
>
> - Resuelve el problema de acceso al repositorio y sube los archivos a GitHub.
> - Mantén el repositorio privado.
> - Verifica que el PDF contenga el enlace correcto al repositorio.
> - Realiza el commit definitivo.
> - Crea y sube la etiqueta avance-1 sin sobrescribir etiquetas existentes.
> - Conserva la versión actual del skill como línea base del Avance 1.
> - Comprueba que todos los entregables estén disponibles en la etiqueta remota.
> - Documenta Expo Go como modalidad de entrega indicada por el estudiante, sin inventar una autorización docente.
> - Genera el ZIP y PDF definitivos.
>
> No desarrolles todavía el Avance 2. Si existe un problema de autenticación con GitHub, ayúdame a resolverlo.
>
> Al finalizar, indícame exactamente qué archivos y enlaces debo entregar en el aula virtual.

Codex conservó el contenido de mobile-app-builder v1.1 y actualizó los enlaces del PDF y del README para la entrega. El estudiante autorizó el cierre. La decisión de usar Expo Go no acredita una exención de Google Play. La verificación del remoto se realiza después de generar el commit y se informa por separado.
