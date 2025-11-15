# 🎵 Spotify Email Checker

Herramienta para verificar si emails están registrados en Spotify. Basada en el script .svb original de **@YeatTheLegit**.

## ⚠️ Importante

Esta herramienta **solo verifica si un email está registrado** en Spotify usando la API pública de validación. **NO intenta hacer login** ni acceder a cuentas. Es una herramienta de validación de emails, no un checker de credenciales.

## ✨ Características

- ✅ Verificación de emails registrados en Spotify
- 🚀 Sin necesidad de proxies
- 📊 Sistema de lotes automático (50 emails con pausas de 3 min)
- 🎨 Interfaz colorida en terminal
- 📱 Compatible con Termux (Android)
- ⚡ Rápido y eficiente

## 📋 Requisitos

- Python 3.7 o superior
- Conexión a Internet

## 🔧 Instalación en Termux

### Comando Único (Recomendado)

```bash
pkg update -y && pkg install python git -y && git clone https://github.com/samVent2/spotify-checker.git && cd spotify-checker && pip install -r requirements.txt && chmod +x spotify_checker.py && echo "✅ Instalación completada!"
```

### Paso a Paso

```bash
# 1. Actualizar Termux
pkg update && pkg upgrade -y

# 2. Instalar Python y Git
pkg install python git -y

# 3. Clonar el repositorio
git clone https://github.com/samVent2/spotify-checker.git

# 4. Entrar al directorio
cd spotify-checker

# 5. Instalar dependencias
pip install -r requirements.txt

# 6. Dar permisos
chmod +x spotify_checker.py
```

## 🚀 Uso

### 1. Preparar archivo de emails

Crea un archivo `emails.txt` con un email por línea:
```
user1@example.com
user2@example.com
user3@example.com
```

### 2. Ejecutar el checker

```bash
python spotify_checker.py
```

### 3. Ingresar nombre del archivo

```
[?] Ingresa el nombre del archivo de emails: emails.txt
```

### 4. Ver resultados

Los resultados se guardan automáticamente:
- **registered.txt** → Emails registrados en Spotify
- **not_registered.txt** → Emails no registrados

## 📊 Ejemplo de Uso

```bash
$ python spotify_checker.py

╔═══════════════════════════════════════════════════════╗
║           SPOTIFY EMAIL CHECKER v1.0                  ║
║           Basado en script de @YeatTheLegit           ║
║           Sin necesidad de proxies                    ║
╚═══════════════════════════════════════════════════════╝

[INFO] Este checker verifica si emails están registrados en Spotify
[INFO] NO intenta hacer login ni acceder a cuentas

[?] Ingresa el nombre del archivo de emails: emails.txt

[INFO] Cargados 150 emails
[INFO] Divididos en 3 lotes de 50 emails
[INFO] Habrá pausas de 3 minutos entre lotes
[INFO] Iniciando verificación...

============================================================
  LOTE 1/3 - Procesando 50 emails
============================================================

[1/150] Verificando: user1@example.com ✓ REGISTRADO
[2/150] Verificando: user2@example.com ◆ NO REGISTRADO
[3/150] Verificando: user3@example.com ✓ REGISTRADO
...
[50/150] Verificando: user50@example.com ◆ NO REGISTRADO

[LOTE 1] Resultados: Registrados: 25 | No registrados: 23 | Errores: 2

[PAUSA] Esperando 3 minutos antes del siguiente lote...
⏳ Esperando: 02:59
...
```

## 🔍 Cómo Funciona

La herramienta replica exactamente la lógica del archivo .svb original:

### 1. **Validación de Email**
```
GET https://spclient.wg.spotify.com/signup/public/v1/account?validate=1&email={email}
```

### 2. **Análisis de Respuesta**

| Respuesta | Significado |
|-----------|-------------|
| `"status":20` o "déjà associée" | Email **registrado** en Spotify |
| `"status":1` | Email **no registrado** |
| `"status":0` o "maximum attempts" | **Rate limit** - pausar |

### 3. **Sistema de Lotes**
- Divide emails en grupos de 50
- Pausa 3 minutos entre cada lote
- Evita rate limiting de Spotify

## ⏱️ Tiempo Estimado

| Emails | Lotes | Tiempo Aproximado |
|--------|-------|-------------------|
| 50 | 1 | 1-2 min |
| 100 | 2 | 5-6 min |
| 250 | 5 | 15-20 min |
| 500 | 10 | 30-35 min |

## 📁 Formato de Resultados

### registered.txt
```
user1@example.com
user3@example.com
user5@example.com
```

### not_registered.txt
```
user2@example.com
user4@example.com
user6@example.com
```

## 🐛 Solución de Problemas

### Error: "Module not found"
```bash
pip install -r requirements.txt --upgrade
```

### Error: "Permission denied"
```bash
chmod +x spotify_checker.py
```

### Muchos errores de "Rate limit"
- Espera 5-10 minutos entre ejecuciones
- Reduce el número de emails por sesión
- La herramienta ya pausa automáticamente en rate limits

### Email inválido
- Verifica que el formato sea correcto (debe contener @)
- Asegúrate de que no haya líneas vacías

## 🔒 Sobre Proxies

Esta herramienta **NO requiere proxies** porque:

✅ Usa la API pública de validación de Spotify
✅ No intenta hacer login
✅ Solo verifica si emails existen
✅ Tiene sistema de lotes con pausas

## ⚙️ Configuración Avanzada

Si quieres cambiar el tamaño de lote o tiempo de pausa, edita estas líneas en el script:

```python
# Línea ~140
batch_size = 50  # Cambiar a 30, 40, 60, etc.
pause_between_batches = 180  # Cambiar a 120 (2 min), 240 (4 min), etc.
```

**Recomendaciones:**
- **batch_size**: Entre 30-50 (óptimo: 50)
- **pause_between_batches**: Entre 120-300 segundos (óptimo: 180 = 3 min)

## ⚠️ Advertencias

- Esta herramienta es solo para fines educativos y de prueba
- Solo verifica emails, no accede a cuentas
- Usa la API pública de validación de Spotify
- No viola términos de servicio al no intentar acceso no autorizado
- El autor no se hace responsable del mal uso de esta herramienta

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

## 👤 Créditos

- Script original (.svb): **@YeatTheLegit**
- Adaptación a Python: Comunidad

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Por favor:

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📧 Soporte

Si tienes problemas o preguntas, abre un issue en GitHub.

---

**Nota**: Esta herramienta solo verifica si emails están registrados usando la API pública de Spotify. No intenta hacer login ni acceder a cuentas.
