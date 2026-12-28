<div align="center">

<a href="https://github.com/griffin-it-consulting"><img src="assets/banner.es.png" alt="AWS 07/07 · AWS AI Business Automation Platform" width="100%"></a>

# AWS AI Business Automation Platform

**¿Puede una consulta repetida generar un segundo envío después de la aprobación humana?**

[![Estado de las pruebas](https://github.com/griffin-it-consulting/aws-ai-business-automation/actions/workflows/checks.yml/badge.svg?branch=main)](https://github.com/griffin-it-consulting/aws-ai-business-automation/actions/workflows/checks.yml)

[English](README.md) · [Evidencia (4)](#probada-en-local) · [Arquitectura](#arquitectura) · [Pruébala](#pruébala) · [Alcance](#alcance) · [Contacto](#contacto)

</div>

## Probada en local

El flujo esperó la aprobación. Dos ejecuciones con SQLite dejaron **un contacto y un envío simulado**.

26 dic 2026 · Windows · Python 3.10.11 · Código base [`043333e`](https://github.com/griffin-it-consulting/aws-ai-business-automation/commit/043333e32ed17488f5a5ff682eeed5b49f6cb2a2)

<p><a href="assets/local-test/02-consulta-repetida.png">
  <picture>
    <source media="(max-width: 700px)" srcset="assets/evidence-mobile-es.svg">
    <img src="assets/evidence-es.svg" width="100%" alt="Resumen de la prueba · SIMULACIÓN LOCAL · 1 envío simulado. Ejecuciones 2. Contactos 1. Propuestas 1.">
  </picture>
</a></p>

[Captura original · 1280 × 706](https://raw.githubusercontent.com/griffin-it-consulting/aws-ai-business-automation/main/assets/local-test/02-consulta-repetida.png) · [Modo cine](https://griffin-it-consulting.github.io/?lang=es#evidence-ai-business-automation) · [Registro de validación](VALIDATION.md#local-run-with-screenshots--2026-12-26)

<details>
<summary><b>Ver las 4 capturas originales</b></summary>

**01 · Dos ejecuciones con la misma consulta**

[![PowerShell muestra una entrega simulada después de cada ejecución y una sola propuesta en el resumen.](assets/local-test/02-consulta-repetida.png)](https://raw.githubusercontent.com/griffin-it-consulting/aws-ai-business-automation/main/assets/local-test/02-consulta-repetida.png)

[PNG · 1280 × 706](assets/local-test/02-consulta-repetida.png) · [Modo cine](https://griffin-it-consulting.github.io/?lang=es#evidence-ai-business-automation)

**02 · Informe de prueba con datos ficticios**

[![Informe de prueba con datos ficticios](assets/local-test/04-informe.png)](https://raw.githubusercontent.com/griffin-it-consulting/aws-ai-business-automation/main/assets/local-test/04-informe.png)

[PNG · 1280 × 900](assets/local-test/04-informe.png) · [Modo cine](https://griffin-it-consulting.github.io/?lang=es#evidence-ai-business-automation/2)

**03 · Pruebas locales de la revisión original**

[![Pruebas locales de la revisión original](assets/local-test/03-pruebas.png)](https://raw.githubusercontent.com/griffin-it-consulting/aws-ai-business-automation/main/assets/local-test/03-pruebas.png)

[PNG · 1280 × 850](assets/local-test/03-pruebas.png) · [Modo cine](https://griffin-it-consulting.github.io/?lang=es#evidence-ai-business-automation/3)

**Otras capturas**

- [Pausa y aprobación del envío simulado](assets/local-test/01-pausa-y-aprobacion.png) · 1698 × 1016

</details>

- **Pruebas** · La ejecución de referencia superó 22 pruebas por sistema operativo. [CI](https://github.com/griffin-it-consulting/aws-ai-business-automation/actions/runs/51962231628)
- **Seguridad** · Secretos, código Python y sintaxis de los flujos de GitHub Actions. [Análisis](https://github.com/griffin-it-consulting/aws-ai-business-automation/actions/runs/52077184662)

> **Límite de la prueba.** Se simuló la entrega sin AWS, modelos de IA ni mensajes a clientes. [Alcance](#alcance)

<details>
<summary><b>Resultados y condiciones de la prueba</b></summary>

**Dos ejecuciones, un solo envío simulado.** Al repetir la misma consulta, el registro conservó un contacto y una propuesta entregada. La prueba usó datos ficticios en Windows, sin AWS, modelos de IA ni envíos reales.

| Qué se probó | Resultado |
| --- | --- |
| Antes de aprobar | El proceso se detiene en `waiting_approval`, sin envíos |
| Después de aprobar | Termina con un envío simulado |
| La misma consulta repetida | Sigue habiendo un contacto y un envío simulado |
| Pruebas automáticas de la captura original | 21 aprobadas |

Prueba local con datos ficticios. Los comandos para repetirla figuran en [Pruébala](#pruébala).

</details>

### Verificación en GitHub Actions

[Pruebas automatizadas](https://github.com/griffin-it-consulting/aws-ai-business-automation/actions/runs/52077184621) · [Seguridad](https://github.com/griffin-it-consulting/aws-ai-business-automation/actions/runs/52077184662) · [e561737](https://github.com/griffin-it-consulting/aws-ai-business-automation/commit/e561737b173d99de978d68376f7d63599b987629)

<details>
<summary><b>Ejecución de referencia y metodología</b></summary>

**GitHub Actions** · [Dos ejecuciones con la misma base SQLite en Ubuntu y Windows](https://github.com/griffin-it-consulting/aws-ai-business-automation/actions/runs/51962231628) · [e1e67df](https://github.com/griffin-it-consulting/aws-ai-business-automation/commit/e1e67df4e7a4e83598191d5b845a0c6908b3ab3b)

**22 pruebas superadas por sistema operativo.** Se repitió la consulta en dos procesos que compartían la misma base SQLite. El envío se simuló.

</details>

## Arquitectura

![Prueba local · dos ejecuciones. Python CLI → SQLite → Informe JSON. Diseño AWS propuesto · sin desplegar. Step Functions → AWS Lambda → DynamoDB.](assets/architecture-es.svg)

**¿Puede un reintento duplicar el envío?** Dos procesos usaron la misma base SQLite y conservaron una entrega simulada. El revisor es ficticio. No se contactó con clientes ni se utilizaron modelos de IA.

**Próxima validación.** Probar en un entorno aislado que un permiso vencido detenga la operación y que un reintento conserve una sola decisión, incluso si el proveedor no confirma la entrega.

[Vista de arquitectura](assets/architecture-es.svg) · [Implementación](automation_platform/engine.py) · [Prueba de consola](tests/test_demo_replay.py) · [Ver captura relacionada](assets/local-test/01-pausa-y-aprobacion.png)

Cada paso se guarda en una base de datos SQLite en tu computador. La aprobación queda unida al texto exacto que se revisó y vuelve a comprobarse justo antes del envío.

[Arquitectura y límites de confianza](architecture/README.md) · [Decisiones de diseño](ARCHITECTURE-DECISIONS.md) · [Flujo local](architecture/local-sales.mmd)

<details>
<summary><b>Detalles técnicos</b></summary>

- **Motor.** Python, sin dependencias externas ni conexiones de red.
- **Flujo.** Contrato JSON con intenciones de calificación y vigencia de la aprobación configurables. El orden de los pasos es fijo.
- **Control.** Hash del contenido, vencimiento, revisor distinto del solicitante y consentimiento vigente.
- **Integraciones.** Ninguna conectada. [Estado de cada una](INTEGRATION-COMPATIBILITY.md)

| Carpeta | Contenido |
| --- | --- |
| [automation_platform](automation_platform/) | Motor, flujo e informes |
| [config](config/) / [examples](examples/) | Configuración y consulta de ejemplo |
| [tests](tests/) | Pruebas de repetición, aprobación, vencimiento y consentimiento |

</details>

<details>
<summary><b>Problema, decisiones y entregables</b></summary>

## El problema

Quieres responder más rápido a quienes preguntan por tus servicios. Antes de conectar un CRM o enviar mensajes automáticos, alguien tiene que decidir:

- ¿Quién revisa la respuesta antes de que salga?
- ¿Qué pasa si la misma consulta llega dos veces?
- ¿Se puede escribir a alguien que retiró su consentimiento?
- ¿Cómo se sabe después quién aprobó qué?

Automatizar sin estas reglas puede terminar en mensajes repetidos o en respuestas que nadie revisó.

## Qué entrega esta demostración

Es un flujo de ventas completo que funciona en tu computador, con contactos ficticios y envíos simulados. Sirve para acordar las reglas antes de conectar sistemas reales.

**No usa inteligencia artificial ni AWS.** El nombre del proyecto describe hacia dónde podría crecer. Hoy las respuestas salen de plantillas fijas.

| Pregunta | Qué puedes revisar |
| --- | --- |
| ¿Quién aprueba? | Una pausa que espera a un segundo revisor antes de enviar |
| ¿Y si llega repetida? | La misma consulta no crea otro contacto ni otro envío |
| ¿Y si cambia algo? | El envío se bloquea si cambia el texto, vence la aprobación o se retira el consentimiento |
| ¿Qué queda pendiente? | Un resumen de propuestas, sin nombres ni correos |
| ¿Qué queda registrado? | Un informe en HTML y JSON con el historial |

![Informe local con datos ficticios](assets/sales-report.png)

<div align="center"><sub>Informe de la demostración, con datos ficticios.</sub></div>

</details>

## Pruébala

Ejecuta el flujo dos veces con la misma base SQLite. Revisa el total de contactos y de envíos simulados después de la segunda ejecución.

<details>
<summary><b>Reproducir la prueba local paso a paso</b></summary>

Todo esto se ejecuta en tu computador. Necesitas Git y Python 3.10 o posterior, sin instalar nada más. No hace falta una cuenta de AWS y no se envía ningún mensaje.

**Windows (PowerShell)**

```powershell
git clone https://github.com/griffin-it-consulting/aws-ai-business-automation.git
cd aws-ai-business-automation
python -m automation_platform demo
python -m automation_platform demo
python -m automation_platform overview
```

**Linux (Bash)**

```bash
git clone https://github.com/griffin-it-consulting/aws-ai-business-automation.git
cd aws-ai-business-automation
python3 -m automation_platform demo
python3 -m automation_platform demo
python3 -m automation_platform overview
```

La demostración se ejecuta dos veces a propósito: el resultado sigue siendo **un contacto y un envío simulado**. Abre `.local/report.html` para ver el informe.

Para ver la pausa, sigue la [guía de flujos](docs/WORKFLOWS.md) (en inglés). El proceso se detiene en `waiting_approval` hasta que otra persona aprueba, y después continúa donde quedó.

[Todos los comandos](QUICKSTART.md) · [Guía para mostrarla](commercial/DEMO-GUIDE.md)

</details>

## Alcance

[Registro completo de validación](VALIDATION.md) · Cobertura, riesgos y comprobaciones pendientes

<details>
<summary><b>Cobertura, validaciones anteriores y limitaciones</b></summary>

**Esto es una demostración con datos ficticios.** Los contactos, mensajes y revisores son ejemplos. No provienen de un cliente y este repositorio no presenta ventas ni resultados obtenidos.

**Qué se validó.** El 25 de diciembre de 2026, GitHub Actions aprobó [21 pruebas de Python, la demostración y los dos instaladores](https://github.com/griffin-it-consulting/aws-ai-business-automation/actions/runs/51781879304), en Linux y Windows. El [análisis de seguridad](https://github.com/griffin-it-consulting/aws-ai-business-automation/actions/runs/51781879286) no encontró secretos. Las mismas comprobaciones se ejecutan en cada cambio.

**Qué no incluye**

- Modelos de inteligencia artificial, infraestructura de AWS ni código Terraform.
- Conexión con un CRM, WhatsApp, correo, calendario o n8n.
- Aplicación web, inicio de sesión ni separación entre empresas.

Cada integración real requiere desarrollo y pruebas aparte.

**Otros límites**

- Los nombres de revisores son simulados. Quien puede editar la base de datos puede saltarse los controles.
- El análisis automático busca secretos y errores de código. No es una auditoría de seguridad.

**Costos y seguridad.** La demostración no genera cargos de AWS ni de modelos. Una versión conectada sí tendría [costos de proveedores](COST-ESTIMATION.md). Los datos se guardan sin cifrar y el informe detallado incluye los datos de contacto: usa solo datos ficticios. No garantiza más ventas ni ahorro de trabajo. [Seguridad](SECURITY.md) · [Privacidad](PRIVACY.md)

</details>

## Contacto

Elige un canal de entrada e indica qué respuestas requieren aprobación humana.

**[Solicitar una revisión](https://griffin-it-consulting.github.io/?lang=es#contacto)** · [Email](mailto:emanuelgm1998@gmail.com)

[Piloto propuesto](COMMERCIAL-BRIEF.es.md) · [Qué cubre](PRODUCT.md) · [Comparar soluciones](https://github.com/griffin-it-consulting/griffin-it-consulting/blob/main/SOLUTIONS.es.md) · [Versión 0.2.0 (preliminar)](https://github.com/griffin-it-consulting/aws-ai-business-automation/releases/tag/v0.2.0-preview)

**Licencia.** [Solo evaluación](LICENSE.md). Puedes leer el código y probarlo para evaluarlo. El uso comercial, el uso en producción y la redistribución requieren un acuerdo escrito con el autor. No es una licencia de código abierto.

Alcance, precio y soporte se acuerdan por separado. Este repositorio no incluye un servicio gestionado ni un acuerdo de nivel de servicio (SLA). El proyecto es independiente y no está afiliado a AWS ni avalado por AWS.

## Autor

**Emanuel G.Michea** · [GitHub](https://github.com/griffin-it-consulting) · [LinkedIn](https://www.linkedin.com/in/emanuel-g-michea-b6b202449/) · [Griffin IT Consulting](https://griffin-it-consulting.github.io/?lang=es)

<p>
<a href="https://www.credly.com/badges/c7b45e88-75bf-41cf-9637-da95e00c4543"><img src="assets/aws-developer.png" alt="" height="30" align="middle">&nbsp; AWS Certified Developer – Associate</a><br>
<a href="https://www.credly.com/badges/896d0fff-96f8-4eb8-8428-bc3d9430b7ce"><img src="assets/security-plus.png" alt="" height="30" align="middle">&nbsp; CompTIA Security+ ce</a><br>
<a href="https://www.credly.com/badges/f972389d-ac86-4ac6-8838-763461348dc6"><img src="assets/amd-rocm-associate.png" alt="" height="30" align="middle">&nbsp; AMD ROCm Certified Associate</a>
</p>

<p>
<a href="https://www.credly.com/users/emanuel-gonzalez-michea/badges/credly"><img src="assets/credly.png" alt="Credly by Pearson" height="17" align="middle"></a>
</p>

---

<div align="center">

[06 · Intelligent FinOps](https://github.com/griffin-it-consulting/aws-intelligent-finops/blob/main/README.es.md) &nbsp; → &nbsp; **07 / 07**

</div>
