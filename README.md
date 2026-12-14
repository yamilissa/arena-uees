# ARENA · Avance 1
UEES · Sistemas Inteligentes · Ecuador

Propuesta de aplicación móvil para iOS y Android que coordina duelos gratuitos 1v1 que se juegan fuera de ARENA. El catálogo incluye Fortnite, EA Sports FC, Rainbow Six Siege, Call of Duty, Rocket League y Clash Royale. Todas las modalidades esperan verificación. Solo se trabajó hasta diseño.

## Entrega móvil prevista
El estudiante eligió Expo Go para demostrar y entregar la aplicación. Se propone React Native con Expo y TypeScript, navegación con Expo Router y Supabase como backend. PostgreSQL guardará los datos, Auth identificará a los participantes, Realtime comunicará cambios y Storage protegerá las capturas. Solo se admitirán dependencias compatibles con Expo Go en iOS y Android.

Este avance contiene documentos y pantallas estáticas. No hay una aplicación ejecutable, un QR de demostración ni pruebas en dispositivos. Consultar la [revisión para Expo Go](evidencias/EXPO-GO.md) y la [arquitectura](docs/ARQUITECTURA.md).

## Revisión por criterio
Los pesos corresponden a la tabla de Avance 1 en Proyecto_SI_2P_2026.docx. No son una calificación.

| Criterio | Peso | Evidencia y límites |
|---|---:|---|
| Caso de negocio | 25 | [PDF de una página](docs/Caso%20de%20negocio%20-%20ARENA.pdf) y [descubrimiento](docs/DESCUBRIMIENTO.md). Emprendimiento en definición, problema pendiente de validación. La meta del 70 % en 14 días es una propuesta. |
| Estructura y calidad del skill | 30 | [v1.1](skill/SKILL.md) con YAML, seis etapas, tres referencias y una plantilla. [Aplicación al diseño móvil](evidencias/EXPO-GO.md). |
| Requisitos y prototipo | 20 | [15 historias](docs/HISTORIAS-DE-USUARIO.md), [reglas](docs/ALCANCE-Y-REGLAS.md), [requisitos no funcionales](docs/REQUISITOS-NO-FUNCIONALES.md), [arquitectura](docs/ARQUITECTURA.md) y [mapa con 11 pantallas](prototipo/ARENA%20-%20Prototipo%20multijuego.pdf). |
| Repositorio y cuenta | 10 | [Repositorio privado](https://github.com/yamilissa/arena-uees). El docente necesita acceso y debe poder consultar la etiqueta avance-1. Falta evidencia de Google Play o sustitución aceptada. |
| Bitácora de IA | 15 | [Registro](BITACORA-IA.md), [sesión independiente](evidencias/SESION.md) y [decisiones](evidencias/USO-DEL-SKILL.md). Los registros anteriores incluyen extractos. |

## Cómo revisar
Las especificaciones vigentes son docs/ y prototipo/. La primera sesión independiente se conserva como antecedente histórico. La segunda corresponde a Expo Go. La copia instalada en .agents/skills/mobile-app-builder/ reproduce skill/ sin cambios. La invocación fue explícita. Para regenerar los PDF desde docs/CASO-DE-NEGOCIO.md y prototipo/FUENTE-WIREFRAMES.md, ejecutar `python herramientas/pdf.py` desde la raíz con ReportLab instalado.

## Condición académica pendiente
El estudiante indicó que la entrega se hará con Expo Go. La consigna escrita exige una captura de la cuenta de desarrollador de Google Play creada o en verificación. No se adjunta una cuenta ni se presume exención. Pregunta preparada, sin enviar:

> Profesor, ARENA se está diseñando para Expo Go en iOS y Android. Para el Avance 1, ¿qué evidencia debemos presentar en lugar de la captura de la cuenta de Google Play? ¿Se mantiene ese requisito?

## Versión de entrega
[Avance 1 en GitHub](https://github.com/yamilissa/arena-uees/tree/avance-1) · [Caso de negocio](docs/Caso%20de%20negocio%20-%20ARENA.pdf) · [Mapa y prototipo](prototipo/ARENA%20-%20Prototipo%20multijuego.pdf)

La etiqueta `avance-1` identifica la versión que se debe evaluar. El repositorio es privado y requiere acceso para el docente. El skill v1.1 de esta etiqueta es la línea base. Las revisiones posteriores deben conservar esta referencia intacta.
