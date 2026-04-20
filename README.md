# Wazuh Gmail Alerting Lab

![Wazuh](https://img.shields.io/badge/Wazuh-XDR-blue)
![Gmail](https://img.shields.io/badge/Gmail-Alerting-red)
![Postfix](https://img.shields.io/badge/Postfix-Relay-orange)
![Amazon Linux](https://img.shields.io/badge/Amazon%20Linux-2023-232F3E)
![Status](https://img.shields.io/badge/status-validated-success)

Laboratorio orientado a demostrar cómo una alerta real generada por Wazuh puede enviarse por correo a Gmail usando un relay SMTP local con Postfix.

---

## Resumen ejecutivo

Este proyecto documenta la implementación y validación de un flujo de alertamiento por correo desde Wazuh hacia Gmail.

La arquitectura del laboratorio reutiliza un Wazuh Manager ya operativo y agrega una capa de notificación mediante Postfix como relay SMTP local. La validación se realizó con alertas reales del entorno, confirmando que Wazuh procesa el evento, Postfix lo retransmite y Gmail lo recibe correctamente.

**Flujo validado:**

```text
Fuente de alerta -> Wazuh Manager -> Postfix relay -> Gmail inbox
```

---

## Objetivo

- habilitar el envío de alertas por correo desde Wazuh
- utilizar Postfix como relay SMTP local hacia Gmail
- recibir alertas reales en una cuenta Gmail
- documentar evidencia técnica reproducible
- presentar el flujo como un caso de uso SOC orientado a alertamiento

---

## Alcance

Este laboratorio se enfoca en el envío de alertas por correo a Gmail desde Wazuh.

No incluye:

- malware real
- automatización de respuesta
- integraciones con Telegram o Slack
- workflows SOAR
- correlación avanzada entre múltiples canales de notificación

---

## Arquitectura

```text
Wazuh Alert
   ↓
Wazuh Manager
   ↓
Postfix relay local
   ↓
smtp.gmail.com:587
   ↓
Gmail Inbox
```

---

## Entorno utilizado

### Servidor

- **Plataforma:** `Amazon Linux 2023`
- **Rol:** `Wazuh Manager + Postfix relay`
- **MTA:** `Postfix`

### Destino de correo

- **Proveedor:** `Gmail`
- **Método de autenticación:** `App Password`
- **Requisito:** verificación en dos pasos activada

---

## Configuración de Wazuh

Se configuró el manager para entregar correos al relay local en `localhost`.

Ejemplo de configuración en `configs/wazuh-manager/ossec.conf.example`:

```xml
<ossec_config>
  <global>
    <jsonout_output>yes</jsonout_output>
    <alerts_log>yes</alerts_log>
    <email_notification>yes</email_notification>
    <smtp_server>localhost</smtp_server>
    <email_from>youraccount@gmail.com</email_from>
    <email_to>youraccount@gmail.com</email_to>
    <email_maxperhour>12</email_maxperhour>
    <email_log_source>alerts.log</email_log_source>
  </global>

  <alerts>
    <log_alert_level>3</log_alert_level>
    <email_alert_level>3</email_alert_level>
  </alerts>
</ossec_config>
```

En la implementación final se optó por dejar el alertamiento en modo general a partir de nivel 3, sin limitar el envío a una única regla.

---

## Configuración de Postfix

Se utilizó Postfix como relay local hacia Gmail mediante TLS y autenticación SASL.

Ejemplo en `configs/postfix/main.cf.example`:

```conf
relayhost = [smtp.gmail.com]:587
smtp_use_tls = yes
smtp_tls_security_level = encrypt
smtp_sasl_auth_enable = yes
smtp_sasl_password_maps = hash:/etc/postfix/sasl_passwd
smtp_sasl_security_options = noanonymous
smtp_sasl_tls_security_options = noanonymous
inet_interfaces = loopback-only
inet_protocols = ipv4
```

Ejemplo en `configs/postfix/sasl_passwd.example`:

```conf
[smtp.gmail.com]:587 youraccount@gmail.com:your_16_digit_app_password
```

---

## Implementación resumida

1. Se instaló y habilitó Postfix en Amazon Linux 2023.
2. Se configuró el relay SMTP hacia Gmail.
3. Se validó el envío directo desde Postfix a Gmail.
4. Se ajustó `ossec.conf` para que Wazuh entregara correos a `localhost`.
5. Se configuró el umbral de alertamiento por correo en nivel 3.
6. Se reinició `wazuh-manager`.
7. Se validó la recepción de alertas reales en Gmail.

---

## Resultados obtenidos

La validación fue exitosa.

### Validación del relay

Se comprobó que Postfix podía retransmitir correos correctamente hacia Gmail.

### Validación del flujo completo

Se recibió en Gmail una notificación real generada por Wazuh, lo que confirmó el funcionamiento del pipeline:

- alerta generada en Wazuh
- entrega del correo al relay local
- retransmisión de Postfix a Gmail
- recepción del correo en la bandeja de entrada

---

## Evidencias

Las evidencias principales del laboratorio se guardan en la carpeta `evidence/`.

### Capturas sugeridas

- `01_base_wazuh_alert.png`  
  Alerta visible en Wazuh Dashboard / Threat Hunting

- `02_ossec_email_config.png`  
  Configuración de correo en `/var/ossec/etc/ossec.conf`

- `03_postfix_gmail_config.png`  
  Configuración SMTP en `/etc/postfix/main.cf`

- `04_gmail_received_alert.png`  
  Correo real recibido en Gmail

- `05_postfix_delivery_success.png`  
  Evidencia de `status=sent` en `journalctl -u postfix`

---

## Hallazgos principales

- Wazuh puede integrarse correctamente con Gmail mediante un relay local
- Postfix resuelve el requisito de autenticación SMTP para Gmail
- El flujo de alertamiento es reutilizable para múltiples eventos del entorno
- El laboratorio aporta valor como caso práctico de operación SOC

---

## Limitaciones

- depende de una cuenta Gmail con verificación en dos pasos
- requiere App Password
- no incorpora plantillas avanzadas de correo
- el volumen de alertas puede crecer rápidamente si el umbral es bajo

---

## Mejoras futuras

- ajustar el umbral de alertamiento para reducir ruido
- separar alertas por grupos o categorías
- enviar correos a un buzón SOC compartido
- ampliar el laboratorio con Telegram o Slack
- correlacionar este proyecto con `Wazuh-malware-detection-lab`

---

## Estructura del proyecto

```text
wazuh-gmail-alerting-lab-professional/
├── README.md
├── .gitignore
├── configs/
│   ├── wazuh-manager/
│   │   └── ossec.conf.example
│   └── postfix/
│       ├── main.cf.example
│       └── sasl_passwd.example
├── docs/
│   ├── architecture.md
│   ├── gmail-setup.md
│   ├── testing.md
│   ├── findings.md
│   └── troubleshooting.md
├── scripts/
│   ├── test-mail.sh
│   └── sanitize-evidence.py
├── evidence/

```

---

## Autor

**GONZALO M. PEREZ**
