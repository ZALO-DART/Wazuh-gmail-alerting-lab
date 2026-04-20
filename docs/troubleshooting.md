# Troubleshooting

## Wazuh manager no reinicia

- revisar sintaxis en `/var/ossec/etc/ossec.conf`
- comprobar que no existan bloques duplicados
- revisar `journalctl -xeu wazuh-manager.service`

## El correo no llega a Gmail

- validar App Password
- revisar `journalctl -u postfix`
- verificar que Postfix tenga salida a `smtp.gmail.com:587`

## Postfix envía pruebas manuales pero no alertas de Wazuh

- revisar `email_notification`
- revisar `email_alert_level`
- comprobar que `wazuh-manager` haya reiniciado correctamente

## La bandeja recibe demasiadas alertas

- subir el umbral de `email_alert_level`
- segmentar por regla, grupo o destinatario
- usar un buzón dedicado para laboratorio
