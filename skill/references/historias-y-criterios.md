# Historias y criterios verificables

Formato: HU-XX · prioridad Must/Should/Could · Como [actor], quiero [acción], para [beneficio].
- Dado [estado inicial], cuando [acción], entonces [resultado observable].
- Incluye estados alternativos, autorización y validación para operaciones críticas.
- Vincula cada historia con pantalla, dato persistente y prueba prevista. Evita criterios subjetivos como «se ve bien».
- Prioriza el recorrido mínimo de principio a fin antes de mejoras decorativas.

Ejemplo neutral: HU-01. Como cliente, quiero consultar mis reservas para recordar mis citas. Dado que inicié sesión, cuando abro Mis reservas, veo solo las mías. Si no tengo reservas, veo un estado vacío. Si otra cuenta intenta leer mi reserva, se rechaza el acceso.
