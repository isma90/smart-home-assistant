"""
Interfaz de línea de comandos interactiva para el chat multi-usuario.
"""

import sys

from scripts.configs.config import get_settings
from scripts.storage.redis_client import get_redis_client
from scripts.storage.session_store import SessionStore
from scripts.core.user_manager import UserManager
from scripts.core.session_manager import SessionManager
from scripts.core.chat_engine import ChatEngine


def print_separator(char: str = "=", length: int = 70) -> None:
    """Imprime una línea separadora."""
    print(char * length)


def print_welcome() -> None:
    """Imprime el mensaje de bienvenida."""
    print_separator()
    print("🏠 ASISTENTE DE HOGAR INTELIGENTE - Multi-Usuario")
    print_separator()
    print("Este asistente recuerda conversaciones individuales con cada usuario.")
    print("Puedes cambiar de usuario en cualquier momento diciendo tu nombre.")
    print("\nComandos especiales:")
    print("  /historial  - Ver resumen del historial")
    print("  /usuarios   - Listar usuarios con sesiones activas")
    print("  /salir      - Terminar la aplicación")
    print_separator()
    print()


def print_user_info(user_name: str) -> None:
    """Imprime información del usuario actual."""
    if user_name:
        print(f"👤 Usuario actual: {user_name}")
    else:
        print("⚠️  No hay usuario establecido")


def handle_command(
    command: str,
    chat_engine: ChatEngine,
    session_store: SessionStore,
) -> bool:
    """
    Maneja comandos especiales de la CLI.

    Args:
        command: Comando a ejecutar
        chat_engine: Motor de chat
        session_store: Store de sesiones

    Returns:
        True si debe continuar, False si debe salir
    """
    if command == "/historial":
        summary = chat_engine.get_user_history_summary()
        print(f"📜 {summary}\n")
        return True

    elif command == "/usuarios":
        users = session_store.get_all_users()
        if users:
            print("👥 Usuarios con sesiones activas:")
            for user in users:
                print(f"   • {user}")
        else:
            print("No hay usuarios con sesiones activas aún.")
        print()
        return True

    elif command == "/salir":
        print("👋 ¡Hasta luego!")
        return False

    else:
        print(f"❌ Comando no reconocido: {command}")
        print("Usa /historial, /usuarios o /salir\n")
        return True


def main() -> None:
    """Función principal que ejecuta el loop interactivo."""
    # Configurar la codificación UTF-8 para la consola de Windows
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding='utf-8')
        sys.stderr.reconfigure(encoding='utf-8')

    try:
        # 1. Cargar configuración
        settings = get_settings()
        print_welcome()

        # 2. Inicializar componentes
        redis_client = get_redis_client(settings.redis_url)
        session_store = SessionStore(redis_client)
        user_manager = UserManager(session_store)
        session_manager = SessionManager(session_store)
        chat_engine = ChatEngine(user_manager, session_manager)

        # 3. Mostrar mensaje de bienvenida
        print(chat_engine.get_welcome_message())
        print()

        # 4. Loop principal
        while True:
            try:
                # Leer entrada del usuario
                user_input = input("Tú: ").strip()

                if not user_input:
                    continue

                # Manejar comandos especiales
                if user_input.startswith("/"):
                    if not handle_command(user_input, chat_engine, session_store):
                        break
                    continue

                # Procesar mensaje normal
                response = chat_engine.process_message(user_input)

                # Mostrar información del usuario si cambió
                if chat_engine.get_current_user_name():
                    print_user_info(chat_engine.get_current_user_name())

                # Mostrar respuesta
                print(f"Asistente: {response}\n")

            except KeyboardInterrupt:
                print("\n\n👋 ¡Hasta luego!")
                break
            except Exception as e:
                print(f"❌ Error: {str(e)}\n")
                continue

    except RuntimeError as e:
        print(f"Error de configuración: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error inesperado: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
