import smtplib
import pandas as pd
import os
from dotenv import load_dotenv
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
from email.mime.text import MIMEText

# Cargar variables de entorno desde .env
load_dotenv()

# Leer datos de Excel
df = pd.read_excel("correos.xlsx")  # Debe tener columnas: email, name, archivo

# Configurar servidor SMTP desde variables de entorno
smtp_server = os.getenv('SMTP_SERVER', 'smtp-mail.outlook.com')
smtp_port = int(os.getenv('SMTP_PORT', '587'))
user = os.getenv('EMAIL_USER', 'desarrollotecnologia@cucinare.co')
password = os.getenv('EMAIL_PASSWORD')

# Verificar que las credenciales estén configuradas
if not password:
    raise ValueError("La variable de entorno EMAIL_PASSWORD no está configurada")
if not user:
    raise ValueError("La variable de entorno EMAIL_USER no está configurada")

server = smtplib.SMTP(smtp_server, smtp_port)
server.starttls()
server.login(user, password)

for index, row in df.iterrows():
    msg = MIMEMultipart()
    msg['From'] = user
    msg['To'] = row['email']
    msg['Subject'] = "Asunto del correo"

    # Cuerpo del correo
    body = f"Hola {row['name']}, adjunto encontrarás tu archivo."
    msg.attach(MIMEText(body, 'plain'))

    # Adjuntar archivo
    filename = row['archivo']
    with open(filename, "rb") as attachment:
        part = MIMEBase('application', 'octet-stream')
        part.set_payload(attachment.read())
        encoders.encode_base64(part)
        part.add_header('Content-Disposition', f'attachment; filename="{filename}"')
        msg.attach(part)

    # Enviar correo
    server.send_message(msg)
    print(f"Correo enviado a {row['email']}")

server.quit()
