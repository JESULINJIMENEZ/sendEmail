# Envío Masivo de Correos con Python

Este script permite enviar correos electrónicos masivos con archivos adjuntos utilizando datos desde un archivo Excel.

## Requisitos previos

- Python 3.7 o superior instalado en tu sistema
- Un correo electrónico con SMTP habilitado (Microsoft/Outlook, Gmail, etc.)

## Instalación paso a paso

### Paso 1: Clonar o descargar el proyecto

```bash
# Si usas git
git clone https://github.com/JESULINJIMENEZ/sendEmail.git
cd sendEmail

# O simplemente descarga los archivos y navega a la carpeta
cd sendEmail
```

### Paso 2: Crear un entorno virtual

#### En macOS/Linux:
```bash
# Crear el entorno virtual
python3 -m venv .venv

# Activar el entorno virtual
source .venv/bin/activate
```

#### En Windows:
```bash
# Crear el entorno virtual
python -m venv .venv

# Activar el entorno virtual
.venv\Scripts\activate
```

### Paso 3: Instalar las dependencias

```bash
pip install pandas openpyxl python-dotenv
```

### Paso 4: Configurar las credenciales

1. **Copia el archivo de ejemplo de configuración:**
   ```bash
   cp .env.example .env
   ```

2. **Edita el archivo `.env` con tus credenciales:**
   ```bash
   nano .env
   # o usa tu editor favorito: code .env, vim .env, etc.
   ```

3. **Completa la configuración:**
   ```env
   EMAIL_USER=tu_email@outlook.com
   EMAIL_PASSWORD=tu_contraseña_de_aplicacion
   SMTP_SERVER=smtp-mail.outlook.com
   SMTP_PORT=587
   ```

### Paso 5: Obtener credenciales de correo

#### Para Microsoft/Outlook:
1. Ve a [account.microsoft.com](https://account.microsoft.com)
2. Selecciona **Seguridad** > **Opciones de seguridad avanzadas**
3. Activa la **verificación en dos pasos** si no la tienes
4. Ve a **Contraseñas de aplicación**
5. Crea una nueva contraseña de aplicación
6. Usa esta contraseña en el archivo `.env`

#### Para Gmail:
1. Ve a [myaccount.google.com](https://myaccount.google.com)
2. Selecciona **Seguridad**
3. Activa la **verificación en 2 pasos**
4. Ve a **Contraseñas de aplicación**
5. Genera una contraseña para "Correo"
6. Cambia el SMTP_SERVER a `smtp.gmail.com` en `.env`

### Paso 6: Preparar el archivo Excel

Crea un archivo llamado `correos.xlsx` con las siguientes columnas:

| email | name | archivo |
|-------|------|---------|
| destinatario1@email.com | Juan Pérez | /ruta/completa/archivo1.pdf |
| destinatario2@email.com | María García | /ruta/completa/archivo2.pdf |

**Importante:** 
- La columna `archivo` debe contener la ruta completa al archivo
- Los archivos deben existir en las rutas especificadas

### Paso 7: Ejecutar el script

1. **Asegúrate de que el entorno virtual esté activado:**
   ```bash
   # Deberías ver (.venv) al inicio de tu terminal
   # Si no, actívalo:
   source .venv/bin/activate  # macOS/Linux
   # o
   .venv\Scripts\activate     # Windows
   ```

2. **Ejecuta el script:**
   ```bash
   python main.py
   ```

3. **Verifica la salida:**
   ```
   Correo enviado a destinatario1@email.com
   Correo enviado a destinatario2@email.com
   ```

## Configuración avanzada

### Cambiar proveedor de correo

Edita el archivo `.env` según tu proveedor:

#### Microsoft/Outlook (por defecto):
```env
SMTP_SERVER=smtp-mail.outlook.com
SMTP_PORT=587
```

#### Gmail:
```env
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
```

#### Yahoo:
```env
SMTP_SERVER=smtp.mail.yahoo.com
SMTP_PORT=587
```

### Personalizar el mensaje

Edita el archivo `main.py` en la línea del cuerpo del correo:
```python
body = f"Hola {row['name']}, adjunto encontrarás tu archivo."
```

## Solución de problemas

### Error: "ModuleNotFoundError"
```bash
# Asegúrate de que el entorno virtual esté activado
source .venv/bin/activate
# Reinstala las dependencias
pip install pandas openpyxl python-dotenv
```

### Error: "KeyError: 'nombre'"
- Verifica que tu archivo Excel tenga las columnas correctas: `email`, `name`, `archivo`

### Error: "SMTPAuthenticationError"
- Verifica que uses una contraseña de aplicación, no tu contraseña normal
- Asegúrate de que la verificación en 2 pasos esté habilitada
- Verifica el servidor SMTP correcto para tu proveedor

### Error: "FileNotFoundError"
- Verifica que las rutas de los archivos en la columna `archivo` sean correctas
- Usa rutas absolutas completas

## Estructura del proyecto

```
sendEmail/
├── .env                 # Credenciales (NO subir a git)
├── .env.example        # Plantilla de configuración
├── .gitignore          # Archivos a ignorar en git
├── .venv/              # Entorno virtual (NO subir a git)
├── correos.xlsx        # Archivo con datos de destinatarios
├── main.py             # Script principal
├── README.md           # Esta documentación
└── prueba.txt          # Archivo de ejemplo
```

## Seguridad

- ⚠️ **NUNCA** subas el archivo `.env` a repositorios públicos
- 🔐 Usa siempre contraseñas de aplicación específicas
- 🚫 No hardcodees credenciales en el código
- 📁 El archivo `.gitignore` protege archivos sensibles

## Desactivar el entorno virtual

Cuando termines de usar el script:
```bash
deactivate
```
