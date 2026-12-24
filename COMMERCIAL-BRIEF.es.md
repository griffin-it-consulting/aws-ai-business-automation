# AI Business Automation — ficha comercial

[English](COMMERCIAL-BRIEF.md) · [Documentación técnica](README.es.md) · [Selector de soluciones](https://github.com/griffin-it-consulting/griffin-it-consulting/blob/main/SOLUTIONS.es.md)

## Cuándo conviene empezar aquí

Un equipo comercial o consultor necesita evaluar la entrada de prospectos, revisión de respuestas y evidencia de seguimiento antes de elegir integraciones externas. La versión publicada 0.2.0 ofrece un Sales Kit local: CLI Python, CRM SQLite, plantillas de respuesta, revisión con actores simulados, workflows persistentes y reportes HTML/JSON.

El nombre expresa la dirección de la plataforma. Esta vista previa no invoca modelos de IA, envía mensajes reales ni conecta un CRM externo. Los otros cuatro kits y la plataforma cloud no forman parte de la entrega funcional publicada.

## Una evaluación de flujo acotada

Utiliza un prospecto sintético y la [guía de workflows](docs/WORKFLOWS.md). Acuerda intenciones de calificación, regla de consentimiento, responsable de revisión y vigencia de aprobación antes de ejecutar el escenario.

| Actividad de revisión | Evidencia disponible localmente |
| --- | --- |
| Capturar un prospecto y preparar una respuesta | Contacto, evento y propuesta ligada a su contenido |
| Ejecutar hasta la intervención del revisor | Estado de espera persistente e identificador de propuesta |
| Aprobar con otro actor local y reanudar | Una entrega simulada y un registro de seguimiento |
| Repetir la misma ejecución | Sin duplicar la entrega; workflow y entrada originales vinculados |
| Probar rechazo, vencimiento o contenido alterado | Bloqueo de entrega cubierto por pruebas de aceptación |
| Exportar el resultado | Registros HTML/JSON para revisar la evaluación |

Los nombres de revisión son actores de prueba, no identidades organizacionales autenticadas. La separación de funciones en producción requiere identidad y autorización implementadas.

## Aceptación y siguiente alcance

La evidencia registrada comprende dieciocho pruebas locales de aceptación; revisa la [validación](VALIDATION.md). Un piloto local debe producir un proceso comercial acordado, entradas de ejemplo, registros de decisiones y una lista de brechas de integración.

Para un canal o CRM real, acuerda consentimiento, propiedad de credenciales, contratos del proveedor, identidad, conciliación de entregas y recuperación de fallos. Estas integraciones requieren implementación y aceptación separadas; la simulación no demuestra entrega por el proveedor ni conversión de clientes.

## Alcance comercial

Define una fuente de prospectos, un escenario de respuesta y su evidencia antes de ampliar el servicio. Licencia, implementación, cargos de proveedores y soporte se acuerdan por separado; consulta el [estado de licencia](LICENSE.md). Esta vista previa no garantiza aumento de ventas, ahorro laboral ni SLA.

## Definir un piloto

[Contacta a Emanuel Gonzalez Michea](https://www.linkedin.com/in/emanuel-gonzalez-michea/) con la fuente de prospectos, proceso de revisión, CRM/canal deseado y criterios de éxito. Usa ejemplos sintéticos y evita datos de clientes o credenciales en canales públicos.
