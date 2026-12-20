import random

def get_random_question():
    """
    Devuelve una pregunta aleatoria para iniciar una conversación.

    Returns:
        str: Pregunta para iniciar una conversación.
    """
    questions = [
        "¿Cuál es tu recuerdo favorito de la infancia?",
        "Si pudieras tener cualquier superpoder, ¿cuál elegirías y por qué?",
        "¿Cuál es tu lugar favorito para relajarte y desconectar?",
        "¿Qué libro o película te ha influenciado más en la vida?",
        "¿Tienes alguna meta o sueño que te gustaría alcanzar en el futuro?",
        "Si pudieras cenar con cualquier persona, viva o muerta, ¿quién sería?",
        "¿Qué es algo que siempre quisiste aprender pero aún no has tenido la oportunidad?",
        "¿Cuál es el viaje más memorable que has hecho y por qué?",
        "¿Qué actividad te hace sentir más en paz contigo mismo?",
        "¿Hay alguna habilidad o talento oculto que pocas personas conocen sobre ti?",
    ]
    return random.choice(questions)

def main():
    print("¡Hola! Aquí tienes una pregunta para iniciar una conversación:")
    print(get_random_question())

if __name__ == "__main__":
    main()
