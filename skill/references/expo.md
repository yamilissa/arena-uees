# Proyectos con Expo

## Al diseñar
- Identifica los sistemas requeridos y la forma de entrega. Si Expo Go es obligatorio, trata su conjunto de módulos nativos como límite del MVP.
- Relaciona cada pantalla con su ruta, parámetros mínimos, actor, estado de sesión y destino de regreso. Define qué ocurre al volver del segundo plano, perder conexión, denegar permisos o abrir una ruta sin acceso. Valida los permisos también en el servidor.
- Para cada paquete anota necesidad, versión, SDK objetivo, fuente de compatibilidad y estado por sistema. Admite bibliotecas JavaScript compatibles con React Native o módulos nativos incluidos en el cliente elegido. Revisa las dependencias transitivas. Si requiere código nativo ausente, elige otra biblioteca, replantea la interacción o registra el bloqueo. No cambies de cliente sin acuerdo.
- Si el encargo termina en diseño, entrega criterios previstos y detente aquí.

## Solo con construcción autorizada
- Confirma qué SDK admite Expo Go en los dispositivos objetivo. Alinea el proyecto, instala las bibliotecas compatibles mediante `npx expo install` cuando proceda, conserva el archivo de bloqueo y revisa `npx expo install --check` y `npx expo-doctor`. Un diagnóstico limpio por sí solo no acredita ejecución.
- Separa pantallas, lógica de negocio y acceso a datos. Evita credenciales privilegiadas en el cliente. Si usas Expo Router, delimita rutas públicas, privadas y de rol. Restablece el historial al cerrar sesión.
- Para una demostración local usa `npx expo start --go` y documenta cómo conectar los dispositivos al servidor durante la sesión. Un QR temporal depende del servidor y de la conectividad.
- Prueba por sistema el inicio, la reanudación, la navegación, el teclado, las áreas seguras, la accesibilidad y cada módulo nativo. Registra versión del cliente, SDK, dispositivo, resultado y evidencia sin datos privados. Deja como pendiente lo que no se haya ejecutado.
- Si se pide publicación en tienda, trátala como una entrega independiente con sus propios requisitos de firma, distribución, revisión y autorización.

Fuentes de consulta: [bibliotecas](https://docs.expo.dev/workflow/using-libraries/), [Expo Router](https://docs.expo.dev/router/introduction/) y [CLI de Expo](https://docs.expo.dev/more/expo-cli/).
