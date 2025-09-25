
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.application import MIMEApplication
from datetime import datetime

def send_network_alert(attachment_path, recipient):
    # Configuration SMTP (à adapter)
    smtp_server = "smtp.example.com"  # Remplace par ton serveur (ex: "smtp.gmail.com")
    smtp_port = 587
    sender_email = "ton_email@example.com"
    sender_password = "ton_mot_de_passe"  # ⚠️ À remplacer ou utiliser des variables d'environnement

    # Création de l'email
    msg = MIMEMultipart()
    msg['From'] = sender_email
    msg['To'] = recipient
    msg['Subject'] = f"ALERTE RÉSEAU - {datetime.now().strftime('%Y-%m-%d %H:%M')}"

    # Corps du message
    body = """
    Bonjour,

    Une alerte réseau a été détectée. Voir la pièce jointe pour les détails.

    Cordialement,
    Ton Script Python
    """
    msg.attach(MIMEText(body, 'plain'))

    # Pièce jointe (fichier log/rapport)
    with open(attachment_path, "rb") as f:
        attachment = MIMEApplication(f.read(), _subtype="txt")
        attachment.add_header(
            "Content-Disposition",
            "attachment",
            filename=f"alerte_reseau_{datetime.now().strftime('%Y%m%d')}.txt"
        )
        msg.attach(attachment)

    # Envoi via SMTP
    try:
        with smtplib.SMTP(smtp_server, smtp_port) as server:
            server.starttls()
            server.login(sender_email, sender_password)
            server.send_message(msg)
        print("✅ Email envoyé avec succès !")
    except Exception as e:
        print(f"❌ Erreur : {e}")

# Exemple d'utilisation
send_network_alert(
    attachment_path="rapport_reseau.txt",  # Ton fichier créé hier
    recipient="destinataire@example.com"   # Remplace par ton email
)
