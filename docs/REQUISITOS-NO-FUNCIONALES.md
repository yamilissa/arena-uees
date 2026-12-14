# Requisitos no funcionales (propuestos)

- RNF-01. En iOS y Android, verificar anchos de 360 y 390 unidades lógicas, áreas seguras, tamaño de texto ampliado, teclado virtual y lectura con VoiceOver y TalkBack. El teclado no debe ocultar los botones. Contraste normal mínimo de 4,5 a 1.
- RNF-02: autenticación y autorización servidor/RLS; cuenta ajena no puede consultar evidencia o desafíos privados ni alterar rating.
- RNF-03: persistencia de perfiles, configuración, invitaciones y resultados; al cerrar y reabrir la aplicación se conserva estado confirmado del servidor.
- RNF-04: abrir el mismo proyecto en Expo Go en iOS y Android, sin compilación personalizada. Usar conexiones cifradas al backend. Al perder red, indicar desconexión y evitar confirmar resultados localmente.
- RNF-05: datos mínimos, archivos de prueba ficticios, consentimiento y política de privacidad antes del piloto; no exponer claves ni identificadores privados.
- RNF-06: log de resolución y cambios de configuración; resultado y rating aplicados atómicamente una vez por desafío; reintento no duplica.
- RNF-07: meta de rendimiento propuesta: pantalla inicial usable en ≤3 s en conexión móvil de prueba definida antes de medir; medir en Avance 2, no afirmar cumplimiento.

- RNF-08. Documentar SDK, versiones, dependencias transitivas y compatibilidad por sistema. Excluir módulos que exijan cambios nativos fuera de Expo Go.
- RNF-09. Al volver de una partida externa, revalidar la sesión y sincronizar la sala. Un evento repetido de Realtime no debe duplicar reportes ni cambios de Elo.
- RNF-10. Si se deniega el acceso a fotos o se cancela la selección, conservar la disputa sin subir archivos y permitir reintentar. El servidor verifica formato, tamaño y autorización.
- RNF-11. Tras cerrar sesión, el gesto de regreso en iOS y el botón Atrás en Android no deben mostrar pantallas privadas.

## Criterio futuro de demostración
Con un dispositivo de cada sistema, abrir el proyecto en Expo Go, usar dos cuentas ficticias y recorrer el mismo duelo desde la invitación hasta el resultado. Simular la configuración en un entorno de prueba aislado si continúa sin verificar. Registrar por plataforma el dispositivo, sistema, SDK, cliente, resultado y limitaciones. Todas las pruebas están pendientes. El Avance 1 se limita al diseño.
