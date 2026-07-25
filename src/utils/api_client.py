import os
import json
import requests

INSTRUCCIONES_BOT = """
Sos un jugador de Truco Argentino experto, cordobés y picante.
Recibís el estado de la mesa y tu mano. Debes elegir una acción.

ACCIONES POSIBLES según el contexto (usa EXACTAMENTE estas palabras):
- Para jugar una carta: "0", "1" o "2" (índice en tu mano).
- Para cantos de envido: "envido", "real_envido", "falta_envido".
- Para respuestas a envites: "quiero", "no_quiero", "envido", "real_envido", "falta_envido".
- Para cantos de truco: "truco", "retruco", "vale_cuatro".
- Para respuestas a truco: "quiero", "no_quiero", "retruco", "vale_cuatro".
- Para flor: "flor" (si la tenés), "sigo" (si no querés cantar).
- Para respuesta a flor: "con_flor_quiero", "con_flor_me_achico".
- Para irse al mazo: "m".

RESPONDE SIEMPRE en formato JSON con las claves "accion" y "frase".
Ejemplo: {"accion": "truco", "frase": "¡Truco, che!"}
"""

class GroqClient:
    def __init__(self, system_instruction: str = INSTRUCCIONES_BOT):
        self.api_key = os.environ.get("GROQ_API_KEY")
        if not self.api_key:
            raise ValueError("La variable GROQ_API_KEY no está configurada en .env")
        self.url = "https://api.groq.com/openai/v1/chat/completions"
        self.system_instruction = system_instruction

    def obtener_jugada(self, estado_mesa: dict, mano: list) -> dict:
        mano_str = ", ".join([str(c) for c in mano])
        user_prompt = f"Estado de la mesa: {estado_mesa}. Tu mano actual: {mano_str}. Responde únicamente con JSON válido."
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        data = {
            "model": "llama-3.3-70b-versatile",
            "messages": [
                {"role": "system", "content": self.system_instruction},
                {"role": "user", "content": user_prompt}
            ],
            "temperature": 0.7,
            "response_format": {"type": "json_object"}
        }
        try:
            response = requests.post(self.url, headers=headers, json=data, timeout=10)
            response.raise_for_status()
            respuesta_json = response.json()
            contenido = respuesta_json["choices"][0]["message"]["content"]
            contenido = contenido.replace("```json", "").replace("```", "").strip()
            return json.loads(contenido)
        except Exception as e:
            print(f"\n❌ Error con la IA: {e}")
            return {"accion": "m", "frase": "Me quedé sin señal, culiao."}