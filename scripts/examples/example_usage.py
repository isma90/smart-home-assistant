"""
Ejemplo de uso del ChatEngine de forma programática.
Útil para entender cómo integrar el asistente en otras aplicaciones.
"""

from scripts.configs.config import get_settings
from scripts.storage.redis_client import get_redis_client
from scripts.storage.session_store import SessionStore
from scripts.core.user_manager import UserManager
from scripts.core.session_manager import SessionManager
from scripts.core.chat_engine import ChatEngine


def example_basic_usage():
    """Ejemplo básico de uso del ChatEngine."""

    # 1. Cargar configuración
    settings = get_settings()

    # 2. Inicializar componentes
    redis_client = get_redis_client(settings.redis_url)
    session_store = SessionStore(redis_client)
    user_manager = UserManager(session_store)
    session_manager = SessionManager(session_store)
    chat_engine = ChatEngine(user_manager, session_manager)

    # 3. Procesar mensajes
    print("=== Ejemplo 1: Usuario María ===")
    response = chat_engine.process_message("Soy María, hola")
    print(f"Asistente: {response}\n")

    response = chat_engine.process_message("Me gusta la inteligencia artificial")
    print(f"Asistente: {response}\n")

    response = chat_engine.process_message("¿Qué hemos hablado?")
    print(f"Asistente: {response}\n")

    # 4. Cambiar usuario
    print("=== Ejemplo 2: Usuario Juan ===")
    response = chat_engine.process_message("Soy Juan")
    print(f"Asistente: {response}\n")

    response = chat_engine.process_message("Me interesa la programación")
    print(f"Asistente: {response}\n")

    # 5. Volver a María
    print("=== Ejemplo 3: Volver a María ===")
    response = chat_engine.process_message("Soy María de nuevo")
    print(f"Asistente: {response}\n")

    response = chat_engine.process_message("¿Cuál era mi tema favorito?")
    print(f"Asistente: {response}\n")

    # 6. Ver información de usuarios
    print("=== Información de Sesiones ===")
    users = session_store.get_all_users()
    print(f"Usuarios registrados: {users}")


def example_session_persistence():
    """Ejemplo de persistencia de sesiones."""

    settings = get_settings()
    redis_client = get_redis_client(settings.redis_url)
    session_store = SessionStore(redis_client)

    # Cargar sesión existente
    user_id = "test_user_123"
    session = session_store.load_session(user_id)

    if session:
        print(f"✅ Sesión encontrada para {session.user_name}")
        print(f"   Mensajes: {len(session.messages)}")
        for msg in session.messages[-3:]:  # Últimos 3 mensajes
            print(f"   - [{msg.role}]: {msg.content[:50]}...")
    else:
        print(f"❌ No hay sesión para el usuario {user_id}")


def example_user_detection():
    """Ejemplo de detección de usuarios."""

    from scripts.parsers.user_detector import detect_user_from_message

    messages = [
        "Soy María",
        "Me llamo Juan",
        "Hola, soy Pepe",
        "I'm Tom",
        "My name is Alice",
        "Solo hola, sin presentación",
    ]

    print("=== Detección de Usuarios ===")
    for msg in messages:
        detected = detect_user_from_message(msg)
        if detected:
            print(f"✅ '{msg}' → Usuario detectado: {detected}")
        else:
            print(f"❌ '{msg}' → Sin detección de usuario")


if __name__ == "__main__":
    import os
    from dotenv import load_dotenv

    # Cargar variables de entorno
    load_dotenv()

    try:
        print("Ejecutando ejemplos del ChatEngine...\n")
        # example_basic_usage()
        # print("\n" + "="*70 + "\n")
        example_user_detection()
        # print("\n" + "="*70 + "\n")
        # example_session_persistence()

    except Exception as e:
        print(f"Error: {e}")
        import traceback

        traceback.print_exc()
