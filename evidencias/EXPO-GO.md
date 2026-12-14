# Revisión independiente del diseño móvil
13 de diciembre de 2026 · Codex · sesión revision_expo · mobile-app-builder v1.1

## Encargo literal
> Usa $mobile-app-builder de ARENA/.agents/skills/mobile-app-builder para planificar únicamente las etapas 1–3 de ARENA. Lee docs/DESCUBRIMIENTO.md, HISTORIAS-DE-USUARIO.md y ALCANCE-Y-REGLAS.md de ARENA/docs. El estudiante sustituye la web por React Native + Expo + TypeScript, Expo Router, Supabase con Auth, PostgreSQL, Realtime y Storage. MVP solo con dependencias compatibles con Expo Go para iOS y Android. La consigna escrita pide Google Play. Devuelve en español un resumen accionable, máximo 350 palabras, con decisiones de negocio, un criterio de aceptación móvil, navegación y riesgos técnicos. Indica archivos del skill consultados. Sin cambiar archivos ni desarrollar la app.

## Síntesis de la salida y decisiones
1. Mantener los seis títulos, los duelos externos sin dinero, el público adulto en Ecuador y la meta de confirmación bilateral de al menos 70 % durante 14 días. Las cinco entrevistas son una propuesta.
2. Conservar las 15 historias y el Elo por título. Se incorporó el criterio de retorno de HU-07 y HU-08. Extracto literal de la respuesta: «Dado un invitado que deja ARENA en segundo plano tras aceptar, cuando vuelve con conexión, entonces recupera la misma sala y sus reglas originales sin duplicarla. Si la sesión caducó, se solicita acceso antes de mostrar datos privados».
3. Separar acceso público, vistas privadas y gestión por rol. La sesión sugirió pestañas privadas. Se mantuvo el mapa desde Inicio para conservar la navegación del prototipo existente, sin fijar todavía un tipo de barra. Se añadieron rutas, retorno, permisos, desconexión y control de dependencias a la documentación de diseño.

La sesión informó que consultó los cinco archivos siguientes. Se compararon los bytes de la instalación del proyecto con skill/. El YAML de la versión actual se leyó con el paquete yaml de Node. El nombre es mobile-app-builder, la descripción tiene 326 caracteres y hay seis etapas. Se aplicaron únicamente las tres primeras.

| Archivo | SHA-256 |
|---|---|
| assets/plantilla-bitacora.md | 6d72234219ef4593b162326c58889e7d0e21b7683437621acbcf9e1de2107de9 |
| references/calidad-y-seguridad.md | 312b77e471a40561d99a8072ade75e24f965b661b0924e59b33a1a9311563091 |
| references/expo.md | e0fff9c6308c14211f70a2b765ee98cc45a41e7686fc23473f622f17775f4e28 |
| references/historias-y-criterios.md | b9f9d5ea33a1f22611ff95daaeb6e4347f65eebcfad5ce06e7b9d36987df32a7 |
| SKILL.md | 6adde38265dce4c66b34cc8c26e7a51f8538ca572af8444608aa29fa604b663d |

No se ejecutó una aplicación en Expo Go. No se adjunta evidencia de publicación, certificación de dependencias ni autorización docente.
