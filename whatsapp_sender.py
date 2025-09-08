#!/usr/bin/env python3
import os
import json
from twilio.rest import Client
from flask import Flask, request, jsonify
from flask_cors import CORS
import base64
from datetime import datetime

app = Flask(__name__)
CORS(app)

# Configuration WhatsApp
RECIPIENT_NUMBER = "whatsapp:+22944711450"

def get_twilio_client():
    """Initialise le client Twilio"""
    try:
        account_sid = os.environ.get('TWILIO_ACCOUNT_SID')
        auth_token = os.environ.get('TWILIO_AUTH_TOKEN')
        
        if not account_sid or not auth_token:
            print("⚠️  Clés Twilio manquantes dans les variables d'environnement")
            return None
            
        return Client(account_sid, auth_token)
    except Exception as e:
        print(f"❌ Erreur lors de l'initialisation Twilio: {e}")
        return None

def send_whatsapp_message(message_body, media_url=None):
    """Envoie un message WhatsApp"""
    client = get_twilio_client()
    if not client:
        return False
    
    try:
        whatsapp_number = os.environ.get('TWILIO_WHATSAPP_NUMBER', 'whatsapp:+14155238886')
        
        message = client.messages.create(
            body=message_body,
            from_=whatsapp_number,
            to=RECIPIENT_NUMBER,
            media_url=media_url if media_url else None
        )
        
        print(f"✅ Message WhatsApp envoyé avec succès: {message.sid}")
        return True
        
    except Exception as e:
        print(f"❌ Erreur lors de l'envoi WhatsApp: {e}")
        return False

def format_simulation_message(data):
    """Formate les données de simulation pour WhatsApp"""
    timestamp = datetime.now().strftime("%d/%m/%Y à %H:%M")
    
    message = f"""
🏦 *NUEVA SIMULACIÓN DE CRÉDITO*
📅 {timestamp}

👤 *INFORMACIÓN DEL CLIENTE:*
• Nombre: {data.get('nom', 'Non fourni')}
• Teléfono: {data.get('telephone', 'Non fourni')}
• Email: {data.get('email', 'Non fourni')}

💰 *DETALLES DEL CRÉDITO:*
• Monto solicitado: {data.get('montant', 'Non fourni')}€
• Duración: {data.get('duree', 'Non fourni')} meses
• Mensualidad: {data.get('mensualite', 'Non fourni')}€
• TAEG: {data.get('taeg', 'Non fourni')}%
• Costo total: {data.get('cout_total', 'Non fourni')}€

📋 *TIPO DE PROYECTO:*
{data.get('projet', 'Non spécifié')}

---
Simulación realizada desde ESTRUCTURA FINANCIERA
    """.strip()
    
    return message

def format_demande_message(data):
    """Formate les données de demande pour WhatsApp"""
    timestamp = datetime.now().strftime("%d/%m/%Y à %H:%M")
    
    message = f"""
🏦 *NUEVA SOLICITUD DE CRÉDITO*
📅 {timestamp}

👤 *INFORMACIÓN PERSONAL:*
• Nombre: {data.get('prenom', '')} {data.get('nom', '')}
• Fecha de nacimiento: {data.get('date_naissance', 'Non fourni')}
• Teléfono: {data.get('telephone', 'Non fourni')}
• Email: {data.get('email', 'Non fourni')}

🏠 *DIRECCIÓN:*
• Calle: {data.get('adresse', 'Non fourni')}
• Ciudad: {data.get('ville', 'Non fourni')}
• Código postal: {data.get('code_postal', 'Non fourni')}

💼 *SITUACIÓN PROFESIONAL:*
• Profesión: {data.get('profession', 'Non fourni')}
• Empleador: {data.get('employeur', 'Non fourni')}
• Ingresos mensuales: {data.get('revenus', 'Non fourni')}€
• Tipo de contrato: {data.get('type_contrat', 'Non fourni')}

💰 *DETALLES DEL CRÉDITO:*
• Monto solicitado: {data.get('montant', 'Non fourni')}€
• Duración: {data.get('duree', 'Non fourni')} meses
• Finalidad: {data.get('finalite', 'Non fourni')}

📄 *DOCUMENTOS:*
{data.get('documents_info', 'Documentos adjuntos por separado')}

---
Solicitud realizada desde ESTRUCTURA FINANCIERA
    """.strip()
    
    return message

@app.route('/send-simulation', methods=['POST'])
def send_simulation():
    """Endpoint pour envoyer une simulation vers WhatsApp"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'success': False, 'message': 'Données manquantes'}), 400
        
        message = format_simulation_message(data)
        success = send_whatsapp_message(message)
        
        if success:
            return jsonify({'success': True, 'message': 'Simulation envoyée avec succès'})
        else:
            return jsonify({'success': False, 'message': 'Erreur lors de l\'envoi'}), 500
            
    except Exception as e:
        print(f"❌ Erreur dans send_simulation: {e}")
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/send-demande', methods=['POST'])
def send_demande():
    """Endpoint pour envoyer une demande vers WhatsApp"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'success': False, 'message': 'Données manquantes'}), 400
        
        message = format_demande_message(data)
        success = send_whatsapp_message(message)
        
        if success:
            return jsonify({'success': True, 'message': 'Demande envoyée avec succès'})
        else:
            return jsonify({'success': False, 'message': 'Erreur lors de l\'envoi'}), 500
            
    except Exception as e:
        print(f"❌ Erreur dans send_demande: {e}")
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/upload-document', methods=['POST'])
def upload_document():
    """Endpoint pour recevoir et envoyer des documents vers WhatsApp"""
    try:
        if 'file' not in request.files:
            return jsonify({'success': False, 'message': 'Aucun fichier fourni'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'success': False, 'message': 'Nom de fichier vide'}), 400
        
        # Sauvegarder temporairement le fichier
        filename = f"temp_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{file.filename}"
        filepath = os.path.join('/tmp', filename)
        file.save(filepath)
        
        # Envoyer vers WhatsApp (nécessite un serveur web pour l'URL publique)
        # Pour l'instant, on envoie juste une notification
        message = f"📎 *DOCUMENTO RECIBIDO*\n\nNombre del archivo: {file.filename}\nTipo: {file.content_type}\nTamaño: {file.content_length} bytes\n\n⚠️ El documento se ha guardado y será procesado manualmente."
        
        success = send_whatsapp_message(message)
        
        # Nettoyer le fichier temporaire
        try:
            os.remove(filepath)
        except:
            pass
        
        if success:
            return jsonify({'success': True, 'message': 'Document reçu et notifié'})
        else:
            return jsonify({'success': False, 'message': 'Erreur lors de l\'envoi'}), 500
            
    except Exception as e:
        print(f"❌ Erreur dans upload_document: {e}")
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/health', methods=['GET'])
def health_check():
    """Endpoint de vérification de santé"""
    client = get_twilio_client()
    if client:
        return jsonify({'status': 'healthy', 'twilio': 'connected'})
    else:
        return jsonify({'status': 'warning', 'twilio': 'not_configured'})

if __name__ == '__main__':
    print("🚀 Démarrage du service WhatsApp...")
    print(f"📱 Numéro de destination: {RECIPIENT_NUMBER}")
    
    # Vérifier la configuration
    if get_twilio_client():
        print("✅ Configuration Twilio OK")
    else:
        print("⚠️  Configuration Twilio manquante - vérifiez vos variables d'environnement")
    
    app.run(host='0.0.0.0', port=5001, debug=True)