---
name: mobile-app-builder
description: Guía el descubrimiento, requisitos, diseño, construcción, pruebas y publicación de aplicaciones móviles y web para negocios, incluidas apps React Native con Expo y demostraciones en Expo Go. Úsalo al planificar un MVP, crear una app, corregirla, probarla o preparar su despliegue; no para una consulta conceptual sin proyecto.
---

# Mobile App Builder · v1.1

## Principios y control de avance
- Identifica la etapa solicitada y los artefactos ya existentes. No regeneres trabajo aprobado ni avances a construcción si se pidió solo descubrimiento, requisitos y diseño.
- Pregunta solo por decisiones esenciales que falten; separa hechos confirmados, hipótesis, propuestas y pendientes. Nunca inventes entrevistas, clientes, métricas, pruebas, URLs o despliegues.
- Antes de empezar, fija alcance, responsables, presupuesto máximo propuesto y criterios de terminado. Requiere confirmación antes de gastos, publicación externa o cambios irreversibles.
- Lee `references/historias-y-criterios.md` y `references/calidad-y-seguridad.md` cuando corresponda. Usa `assets/plantilla-bitacora.md` para registrar cada iteración real.
- Si el formato de entrega cambia, registra la instrucción del usuario y las discrepancias con la consigna original. No confundas un prototipo con un producto operativo.

- Cuando el proyecto use Expo, consulta `references/expo.md` desde el diseño. Registra por separado el dispositivo objetivo, el cliente de demostración y el canal de distribución. Distingue una exigencia de compatibilidad de una prueba superada.

## 1. Descubrimiento
1. Pregunta por negocio, problema concreto, usuarios, flujo actual, evidencia, propuesta de valor, competencia, ingresos, función inteligente, restricciones y objetivo medible.
2. Reutiliza respuestas ya aportadas. Si no hay entrevistas, declara hipótesis y propone cómo validarlas; no simules testimonios.
3. Entrega un resumen de problema, usuario, alcance, exclusiones, modelo de negocio y métrica con fórmula, meta, periodo y fuente. Indica costos previstos y pendientes.
**Salida:** documento de descubrimiento y caso de negocio. **Puerta:** problema y objetivo explícitos; hipótesis separadas de hechos.

## 2. Requisitos
1. Identifica actores y flujo principal. Redacta al menos ocho historias con ID, prioridad y criterios verificables en formato Dado/Cuando/Entonces; incluye al menos un caso negativo por flujo crítico.
2. Define MVP, fuera de alcance, requisitos de seguridad, privacidad, accesibilidad y persistencia; vincula historias con pantallas y pruebas previstas.
3. Define la función inteligente: entradas, lógica, salidas, explicación, comportamiento sin datos y métrica. Si genera contenido con IA, etiqueta su procedencia.
**Salida:** backlog priorizado, reglas de negocio y criterios de aceptación. **Puerta:** cobertura del flujo principal y condiciones de error.

## 3. Arquitectura y diseño
1. Compara opciones y justifica el stack según plataforma, presupuesto y restricciones. Diseña navegación, al menos cuatro pantallas, estados vacíos/carga/error y wireframes de baja fidelidad.
2. Define entidades, relaciones, permisos por actor, persistencia, servicios y límites de confianza. No expongas claves privadas; valida cambios sensibles en servidor.
3. Vincula pantallas con historias. Revisa el flujo completo y registra decisiones pendientes. Entrega un mapa y prototipo navegable o estático claramente identificado.
**Salida:** arquitectura, modelo de datos, mapa y wireframes. **Puerta:** trazabilidad y flujo revisable. Si solo se pidió Avance 1, detente aquí.

## 4. Construcción
1. Preserva el trabajo existente y usa una rama con dependencias fijadas. Si se elige Expo, alinea React Native y TypeScript con el SDK, organiza las rutas con Expo Router cuando corresponda y revisa la compatibilidad antes de incorporar paquetes. En otras plataformas, sigue las convenciones del entorno elegido.
2. Implementa incrementos pequeños según historias: autenticación, flujo principal, persistencia y función inteligente. Define convenciones de nombres, tipado, módulos y manejo de errores. Mantén secretos en servidor y `.env.example` sin valores reales.
3. Ejecuta lint, chequeo de tipos y build después de cada incremento; guarda resultados y actualiza README y bitácora. Usa datos ficticios de prueba.
**Salida:** código reproducible en `app/`, configuración de ejemplo y registro. **Puerta:** incremento ejecutable y sin fallos críticos conocidos.

## 5. Pruebas
1. Define resultados esperados antes de ejecutar. Cubre historias prioritarias, casos negativos, permisos, acceso entre usuarios, persistencia, accesibilidad, responsive y función inteligente.
2. Ejecuta pruebas automatizadas (al menos cinco) o un plan manual verificable. Registra comando, entorno, resultado real, evidencia, gravedad y corrección; nunca declares aprobado algo no ejecutado.
3. Comprueba claves, validación en servidor, protección de datos y dependencias. Repite pruebas afectadas tras corregir y documenta los límites. Registra hallazgos de usuarios reales únicamente con consentimiento.
**Salida:** registro y evidencias de pruebas, defectos y changelog. **Puerta:** no hay fallos críticos pendientes o se bloquea publicación.

## 6. Publicación
1. Confirma si se solicita una demostración en Expo Go, una distribución de prueba, una entrega web o una publicación en tienda. Para una demostración, documenta la apertura y el entorno reproducible sin afirmar que se publicó en una tienda. Verifica requisitos vigentes en fuentes oficiales antes de publicar y solicita aprobación de gastos y cambios externos.
2. Para web: build de producción, HTTPS, manifest e instalación cuando aplique, política de privacidad pública, variables seguras, acceso de testers y rollback. Para móvil nativo: firma, build, ficha de tienda, política de privacidad, pruebas cerradas y envío autorizado.
3. Verifica la URL o instalación real, registra versión, evidencia y estado. No simules publicación, cuentas ni aprobaciones. Conserva registro de costos, incidencias y cambios de versión.
**Salida:** instrucciones reproducibles, versión, evidencia real del canal y limitaciones. **Puerta:** verificar solo el canal solicitado o registrar el bloqueo.
