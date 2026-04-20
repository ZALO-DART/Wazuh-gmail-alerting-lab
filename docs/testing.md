# Testing

## Objetivo

Confirmar que una alerta real de Wazuh termina en el inbox de Gmail.

## Pasos de validación

1. Probar Postfix directamente con `mail`
2. Validar recepción en Gmail
3. Reiniciar `wazuh-manager`
4. Generar o esperar una alerta real en Wazuh
5. Confirmar que el correo llegue al inbox
6. Revisar `journalctl -u postfix`

## Comandos útiles

### Estado de servicios
```bash
sudo systemctl status postfix
sudo systemctl status wazuh-manager --no-pager
```

### Logs de Postfix
```bash
sudo journalctl -u postfix -n 50 --no-pager
```

### Cola de correo
```bash
postqueue -p
```

## Resultado esperado

- Postfix muestra `status=sent`
- Gmail recibe el correo
- Wazuh continúa operativo
