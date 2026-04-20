# Gmail setup

## Preparar la cuenta Google

1. Activar la verificación en dos pasos.
2. Generar una App Password.
3. Guardar la credencial de forma segura.
4. No publicar la App Password en capturas ni archivos del repositorio.

## Preparar Postfix

1. Crear `/etc/postfix/sasl_passwd`
2. Ejecutar `postmap /etc/postfix/sasl_passwd`
3. Ajustar permisos sobre el archivo y su base `.db`
4. Configurar `main.cf` para usar Gmail como relay SMTP
5. Reiniciar Postfix

## Preparar Wazuh

1. Habilitar `email_notification`
2. Apuntar `smtp_server` a `localhost`
3. Definir `email_from` y `email_to`
4. Ajustar `email_alert_level`
5. Reiniciar `wazuh-manager`

## Recomendación de seguridad

Usa una cuenta dedicada para laboratorio y reemplaza inmediatamente cualquier App Password expuesta accidentalmente.
