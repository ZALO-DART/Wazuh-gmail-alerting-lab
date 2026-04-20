# Arquitectura del laboratorio

## Visión general

Este laboratorio implementa un flujo de notificación por correo desde Wazuh hacia Gmail utilizando Postfix como relay local.

## Componentes

- Wazuh Manager
- Postfix relay local
- Gmail como buzón destino
- alertas reales generadas por Wazuh

## Flujo

```text
Alerta en Wazuh
   ↓
Wazuh Manager
   ↓
Postfix relay local
   ↓
smtp.gmail.com
   ↓
Gmail Inbox
```

## Valor del diseño

El laboratorio demuestra la transición entre detección y notificación operativa, permitiendo que los eventos del entorno sean consumidos directamente desde un buzón de correo.
