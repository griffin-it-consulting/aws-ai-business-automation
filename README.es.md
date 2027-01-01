<img src="assets/banner.es.png" alt="Griffin IT Consulting™ · SERIE AWS 07 / 07 · Business Automation · Aprobación de ventas · Demo local en Python · Emanuel G. Michea" width="100%">

# Flujo de aprobación de ventas (demo local)

[English](README.md) · **Español** · [Portafolio AWS](https://griffin-it-consulting.github.io/?lang=es#projects) · [![Pruebas](https://github.com/griffin-it-consulting/aws-ai-business-automation/actions/workflows/checks.yml/badge.svg?branch=main)](https://github.com/griffin-it-consulting/aws-ai-business-automation/actions/workflows/checks.yml)

> **No usa inteligencia artificial ni AWS.** El nombre del repositorio viene de la idea original. Lo que funciona hoy es un programa de Python en tu computador, con contactos ficticios y envíos simulados.

**El problema:** una respuesta automática puede salir dos veces, o salir sin que nadie la haya revisado.<br>
**Lo que construí:** un flujo que prepara la respuesta, espera a que otra persona la apruebe y registra un solo envío.<br>
**Con qué:** Python sin dependencias externas y SQLite.<br>
**Qué obtuve:** al enviar la misma consulta dos veces quedó un contacto y un envío simulado.<br>
**Hasta dónde llega:** no hay CRM, correo, WhatsApp, página web ni inicio de sesión.

<a id="probada-en-local"></a>

## La prueba principal

[![Dos ejecuciones de la misma consulta dejan un contacto y un envío simulado](assets/evidence-1920/02-consulta-repetida.png)](assets/evidence-1920/02-consulta-repetida.png)

<details>
<summary>Ver las 4 capturas · 1920 px</summary>

1. [Control de envíos duplicados](assets/evidence-1920/02-consulta-repetida.png)
2. [Seguimiento de la propuesta](assets/evidence-1920/04-informe.png)
3. [Validación del flujo de ventas](assets/evidence-1920/03-pruebas.png)
4. [Pausa para revisión humana](assets/evidence-1920/01-pausa-y-aprobacion.png)

</details>

Ejecución del 26 de diciembre de 2026 en Windows. Las 22 pruebas automáticas también corren en Linux. [Registro](VALIDATION.md) · [Más capturas](docs/DETALLES.es.md#probada-en-local)

## Repítela en un minuto

Con Git y Python 3.10 o posterior, sin instalar nada más:

```bash
git clone https://github.com/griffin-it-consulting/aws-ai-business-automation.git
cd aws-ai-business-automation
python -m automation_platform demo
python -m automation_platform demo
python -m automation_platform overview
```

En algunos sistemas el comando es `python3`. El informe queda en `.local/report.html`.

<a id="arquitectura"></a>

## Cómo funciona

![Las consultas ficticias pasan por SQLite, consentimiento y revisión independiente antes del envío simulado. El flujo de AWS es una propuesta.](assets/architecture-es.svg)

**Alcance de la transacción.** SQLite registra el envío simulado y su auditoría en una sola transacción. Al repetir la consulta se registró un único envío. Un proveedor externo podría aceptar el mensaje justo antes de que se corte la conexión, lo que dejaría el resultado sin confirmar.

**Antes de integrar un proveedor.** El flujo propuesto en AWS requiere autenticar la respuesta de aprobación. La prueba debe usar el identificador de la propuesta como clave de idempotencia y simular la pérdida de la confirmación. El reintento debe recuperar el envío original y vincular el comprobante del proveedor con el [registro de auditoría local](automation_platform/engine.py).

[Ampliar diagrama](assets/architecture-es.svg) · [Detalle técnico](architecture/diagrams/local-sales.svg) · [Implementación](automation_platform/engine.py) · [AWS Architecture Icons](https://aws.amazon.com/architecture/icons/)

## Lo que decidí, y por qué

1. **La aprobación vale para un texto exacto.** Se guarda una huella del contenido. Si alguien cambia una palabra después de aprobar, el envío se bloquea.
2. **La base de datos impide los duplicados.** SQLite rechaza la segunda inserción. Es más seguro que comprobar antes en el código, porque dos procesos pueden comprobar a la vez.
3. **Las condiciones se revisan otra vez al enviar.** Entre la aprobación y el envío puede vencer el plazo o retirarse el consentimiento.

## Límites y siguiente paso

- Los nombres de quienes revisan son simulados. Quien pueda editar el archivo de la base puede saltarse los controles.
- Los datos no se cifran: usa solo datos ficticios.
- No se midieron ventas ni ahorro de tiempo.

El siguiente paso útil es conectar un correo de prueba y comprobar qué pasa si el proveedor no confirma la entrega. Ese caso todavía no está resuelto.

[Detalle completo](docs/DETALLES.es.md) · [Guía de flujos](docs/WORKFLOWS.md) · [Decisiones](ARCHITECTURE-DECISIONS.md) · [Privacidad](PRIVACY.md)

[Solo para evaluación](LICENSE.md)

---

<a name="credenciales"></a>
<p align="center"><strong>Emanuel G. Michea</strong> &nbsp;·&nbsp; Ingeniero de nube</p>

<p align="center">
  <a href="https://www.credly.com/badges/c7b45e88-75bf-41cf-9637-da95e00c4543" title="AWS Certified Developer – Associate"><img src="assets/credentials/aws-developer-associate.png" width="46" align="middle" alt="AWS Certified Developer – Associate"></a>
  &nbsp;&nbsp;
  <a href="https://www.credly.com/badges/896d0fff-96f8-4eb8-8428-bc3d9430b7ce" title="CompTIA Security+ ce"><img src="assets/credentials/comptia-security-plus.png" width="51" align="middle" alt="CompTIA Security+ ce"></a>
  &nbsp;&nbsp;
  <a href="https://www.credly.com/badges/f972389d-ac86-4ac6-8838-763461348dc6" title="AMD ROCm Certified Associate"><img src="assets/credentials/amd-rocm-associate.png" width="44" align="middle" alt="AMD ROCm Certified Associate"></a>
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/emanuel-g-michea-b6b202449/" title="LinkedIn"><img src="assets/credentials/linkedin.svg" width="20" align="absmiddle" alt="">&nbsp;LinkedIn</a>
  &nbsp;&nbsp;&nbsp;
  <a href="mailto:emanuelgm1998@gmail.com" title="Correo"><img src="assets/credentials/email.svg" width="20" align="absmiddle" alt="">&nbsp;Correo</a>
</p>
