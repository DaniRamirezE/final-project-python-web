import requests  # Importamos la biblioteca para realizar peticiones HTTP
import json      # Importamos para manejar el formato de datos JSON

def emotion_detector(text_to_analyze):
    """
    Función que envía un texto a la API de Watson NLP 
    para analizar las emociones contenidas.
    """
    
    # URL del servicio de Watson NLP Emotion Recognition
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    
    # Encabezados requeridos por la API
    header = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    
    # Cuerpo de la petición en formato JSON con el texto a analizar
    myobj = { "raw_document": { "text": text_to_analyze } }
    
    # Realizamos la petición POST al servicio
    response = requests.post(url, json=myobj, headers=header)
    
    # Retornamos el texto de la respuesta (el análisis de emociones)
    return response.text

# Ejemplo de uso (opcional, para probar tu código):
# print(emotion_detector("I am so happy that I am learning Python!"))

# Añade esto al final de tu archivo para generar la salida:
resultado = emotion_detector("I love this new technology")
print(resultado)
