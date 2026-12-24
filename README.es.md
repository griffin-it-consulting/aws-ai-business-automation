<div align="center">

<a href="https://github.com/griffin-it-consulting"><img src="assets/banner.es.png" alt="AWS AI Business Automation Platform" width="100%"></a>

# AWS AI Business Automation Platform

**Revisa aprobaciones y consentimiento antes de conectar un CRM o enviar mensajes.**

[![Estado de las pruebas](https://github.com/griffin-it-consulting/aws-ai-business-automation/actions/workflows/checks.yml/badge.svg?branch=main)](https://github.com/griffin-it-consulting/aws-ai-business-automation/actions/workflows/checks.yml)

Serie de arquitectura AWS 07/07 &nbsp;·&nbsp; Arquitectura V2 &nbsp;·&nbsp; Vista previa de ingeniería 0.2.0 &nbsp;·&nbsp; Objetivo 1.0.0 &nbsp;·&nbsp; [English](README.md)

[Arquitectura](#arquitectura) &nbsp;·&nbsp; [Inicio rápido](#inicio-rápido) &nbsp;·&nbsp; [Validación](#validación) &nbsp;·&nbsp; [Consultas comerciales](#distribución-y-consultas-comerciales)

</div>

Base local para evaluar captación de leads, preparación de respuestas, revisión humana y entrega simulada. Esta primera edición conserva el historial y permite repetir escenarios comerciales con resultados inspeccionables.

![Reporte generado con datos sintéticos locales](assets/sales-report.png)

<div align="center"><sub>Reporte local con datos sintéticos.</sub></div>

## Inicio rápido

Usa Python 3.10 o posterior desde la raíz del proyecto.

```bash
python -m automation_platform demo
```

Abre `.local/report.html`. Al repetir la demostración se conservan un contacto y un envío simulado. Los datos son sintéticos y las respuestas usan plantillas deterministas. Los revisores locales representan actores de prueba.

Windows dispone de `scripts/install.ps1` y Bash de `scripts/install.sh`. El instalador crea un entorno virtual local. El instalador Linux está pendiente de prueba.

[Instalación y CLI](QUICKSTART.md) · [Guía de demostración](commercial/DEMO-GUIDE.md)

## Valor para el negocio

Para equipos comerciales y consultores que necesitan comprobar cómo se captura un prospecto, quién revisa la respuesta y qué evidencia queda antes de integrar un CRM o canal real.

| Decisión a evaluar | Evidencia disponible en v0.2.0 |
| --- | --- |
| ¿Qué ocurre al repetir un evento? | Un contacto persistente y una entrega simulada por propuesta |
| ¿Qué autoriza una respuesta? | Propuesta ligada a contenido, vencimiento, consentimiento y revisor local distinto |
| ¿Se puede continuar después de revisar? | Ejecución persistente con pausa, reanudación y exportación HTML/JSON |

**Resultado de una evaluación:** un flujo comercial local inspeccionable y una lista concreta de reglas y conexiones necesarias para el proceso del comprador. Los actores de revisión son simulados y los envíos no salen del entorno local.

[Ficha comercial y evaluación](COMMERCIAL-BRIEF.es.md) · [Elegir otra solución](https://github.com/griffin-it-consulting/griffin-it-consulting/blob/main/SOLUTIONS.es.md)

### ¿Cuántas propuestas requieren atención?

El resumen local cuenta propuestas pendientes, aprobadas, vencidas, sin consentimiento, rechazadas y con entrega simulada. Omite nombres, correos y mensajes. Una base nueva devuelve ceros. Los informes detallados se generan por separado y contienen datos de contacto.

**Prueba local** · Python 3.10+ · [Código](automation_platform/engine.py) · [Pruebas](tests/test_overview.py)

```sh
python -m automation_platform overview
```

## Arquitectura

```mermaid
flowchart LR
    Lead --> Validación --> CRM --> Propuesta --> Aprobación
    Aprobación --> EntregaSimulada --> Seguimiento --> Reporte
    CRM --- SQLite
    Aprobación --- SQLite
```

[Arquitectura y límites de confianza](architecture/README.md) · [Diagrama editable](architecture/local-sales.mmd)

## Reporte local

La captura corresponde al reporte propio del proyecto ejecutado localmente.

## Entrega actual

| Componente | Estado |
| --- | --- |
| Sales Kit local | CLI Python y flujo persistente SQLite implementados |
| Aprobación | Hash, vencimiento, revisor local independiente y consentimiento |
| Reportes | HTML y JSON generados desde la ejecución |
| Otros cuatro kits | Pendientes |
| React y FastAPI | Pendientes |
| Ocho stacks Terraform | Pendientes |
| WhatsApp, CRM externo, n8n y proveedores IA | Pendientes |

La [directiva completa](docs/TARGET-DIRECTIVE.md) define el objetivo de la plataforma. Esta entrega implementa el primer flujo local.

## Workflows configurables

La versión 0.2.0 incorpora contratos JSON versionados, reglas de calificación, vigencia de aprobaciones y pausa/reanudación persistentes. Ejecuta `python -m automation_platform configure`, valida la configuración y reanuda la misma ejecución después de aprobarla. [Guía de workflows](docs/WORKFLOWS.md) · [Ejemplo](config/sales-workflow.json)

## Validación

**En cada cambio:** GitHub Actions ejecuta 21 pruebas Python, la demo local y el empaquetado en Linux y Windows. [Ver los resultados](https://github.com/griffin-it-consulting/aws-ai-business-automation/actions/workflows/checks.yml)

Dieciocho pruebas locales comprueban repetición tras reinicio, concurrencia, expiración, rechazo, cambios de contenido, consentimiento y validación de entradas.

```bash
python -m unittest discover -s tests -v
python scripts/package.py
```

[Resultados registrados](VALIDATION.md) · [Informe de ingeniería](FINAL-ENGINEERING-REPORT.md)

## Código y seguridad

[Motor Python](automation_platform/) · [Pruebas](tests/) · [Seguridad](SECURITY.md) · [Privacidad](PRIVACY.md) · [Costos](COST-ESTIMATION.md) · [Integraciones](INTEGRATION-COMPATIBILITY.md)

## Distribución y consultas comerciales

El paquete incluye código del Sales Kit, pruebas, instalación, documentación, arquitectura y verificaciones SHA-256. La plataforma completa continúa en desarrollo. Licencia, implementación, soporte y costos externos requieren acuerdos específicos.

Para definir una implementación, contacta a **Emanuel Gonzalez Michea** e indica el proceso deseado, los sistemas del cliente y sus criterios de aceptación. [LinkedIn](https://www.linkedin.com/in/emanuel-gonzalez-michea/)

[Alcance del producto](PRODUCT.md) · [Hoja de ruta](COMMERCIAL-ROADMAP.md) · [Licencia](LICENSE.md)

## Autor y credenciales

**Emanuel González Michea** &nbsp;·&nbsp; [GitHub](https://github.com/griffin-it-consulting) &nbsp;·&nbsp; [LinkedIn](https://www.linkedin.com/in/emanuel-gonzalez-michea/)

<a href="https://www.credly.com/badges/c7b45e88-75bf-41cf-9637-da95e00c4543"><img src="assets/aws-developer.png" height="40" alt="AWS Certified Developer – Associate" title="AWS Certified Developer – Associate"></a> &nbsp; <a href="https://www.credly.com/badges/896d0fff-96f8-4eb8-8428-bc3d9430b7ce"><img src="assets/security-plus.png" height="40" alt="CompTIA Security+ ce" title="CompTIA Security+ ce"></a>

<div align="center">

← [06 Intelligent FinOps](https://github.com/griffin-it-consulting/aws-intelligent-finops/blob/main/README.es.md) &nbsp;·&nbsp; [Toda la serie](https://github.com/griffin-it-consulting#serie-de-arquitectura-aws)

</div>
