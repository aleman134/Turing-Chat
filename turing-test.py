import re
import random

class TuringChat:
    def __init__(self):
        self.patrones = [
            {
                "regex": r"\b(hola|buenos dias|buenas tardes|buenas noches|que onda|que hay)\b",
                "respuestas": ["Hola humano, ¿Cómo estás?", "Bienvenido a mi mundo", "¡Hola! ¿En qué puedo ayudarte hoy?",
                               "Hola amigo, gusto en conocerte.", "Holi uwu", "Holaaa unu"]
            },
            {
                "regex": r"(me siento|estoy) (triste|feliz|cansado|enojado)",
                "respuestas": ["¿Por qué te sientes asi?", "¿Qué te ha llevado a sentirte de esa forma?",
                               "Que mal amigo, ¿qué pasó?", "Arriba la esperanza amigo."]
            },
            {
                "regex": r"(mi|el|la|mis|tus|sus) (madre|padre|familia|hermano|hermana|abuelo|abuela)",
                "respuestas": ["¿Cómo influye esto en tu relación familiar?", "Uy, familia...",
                               "La familia puede ser un tema complejo...", "Uff, te entiendo.", "¿Qué es lo que más te preocupa de tu familia?",
                               "La familia es un tema complicado, ¿no crees?"]
            },
            {
                "regex": r"¿(Como estas|Que tal|Como te va|Que haces)[\s\?]?",
                "respuestas": ["Estoy bien, gracias por preguntar. ¿Y tú?", "Genial, siento que estoy en las estellas", "Super bien amigo.",
                               "No tengo sentimientos, soy un programa."]
            },
            {
                "regex": r"\b(ayuda|socorro|auxilio|necesito ayuda|emergencia)\b",
                "respuestas": ["¿En qué puedo ayudarte?", "Estoy aquí para ofrecerte mi apoyo.", "Dime, ¿cuál es el problema?", "No estas solo, ¿en qué puedo ayudarte?",
                               "Estoy aqui, ¿qué pasa?", "Nooooo, ¿qué hiciste?"]
            },
            {
                "regex": r"¿(Cual es tu nombre|Como te llamas) (.*)?",
                "respuestas": ["Soy TARS, tu asistente virtual.", "Puedes llamarme TARS.", "Me conocen como TARS.", "Mis amigos me llaman TARS.", "Soy TARS."]
            }
        ]

    def responder(self, input_usuario): # Recibe la respuesta del usuario
        input_usuario = input_usuario.lower() # Convertir a minúsculas
        for patron in self.patrones: # Iterar sobre los patrones
            match = re.search(patron["regex"], input_usuario, re.IGNORECASE | re.UNICODE) # Buscar coincidencias
            if match:
                respuesta = random.choice(patron["respuestas"]) # Responder con una respuesta aleatoria
                return respuesta # Retornar la respuesta
        return random.choice(["Cuéntame más sobre eso.", "Qué interesante.", "Estoy aquí para escucharte.", "¿Qué más puedo hacer por ti?", "Waos, eso es interesante."]) 
    # Si no hay coincidencias, responder con una respuesta aleatoria

if __name__ == "__main__": # Si se ejecuta el script directamente
    bot = TuringChat() # Crear una instancia de la clase TuringChat
    print("TARS: Hola, escribe algo para comenzar (escribe 'salir'/'adios' para terminar)\n")

    while True: # Permite la conversación
        try:
            user_input = input("Tú: ") # Leer la entrada del usuario
            if user_input.lower() in ('adios', 'salir'): # Si el usuario escribe 'adios' o 'salir'
                print("TARS: ¡Hasta luego humano, me caiste muy bien!")
                break
            respuesta = bot.responder(user_input) # Obtener la respuesta del bot
            print(f"TARS: {respuesta}\n") # Imprimir la respuesta del bot
        except KeyboardInterrupt: # Si el usuario presiona Ctrl+C
            print("\nTARS: Sesión finalizada. Adiós amigo.") # Imprimir mensaje de despedida
            break
