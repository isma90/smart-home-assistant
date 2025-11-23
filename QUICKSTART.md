# 🚀 Guía de Inicio Rápido

Tendrás el asistente funcionando en menos de 5 minutos.

## 1️⃣ Instalación

### Requisitos Mínimos
- Python 3.11+
- Redis (Docker o local)
- API Key de OpenAI

### Pasos

```bash
# 1. Clonar repositorio
git clone https://github.com/tu-usuario/smart-home-assistant.git
cd smart-home-assistant

# 2. Crear entorno virtual
python -m venv .venv
source .venv/bin/activate  # En Windows: .venv\Scripts\activate

# 3. Instalar dependencias
pip install -e .

# 4. Configurar variables de entorno
cp .env.example .env
# Edita .env y añade tu OPENAI_API_KEY
```

## 2️⃣ Iniciar Redis

### Opción A: Docker (Recomendado)
```bash
docker run -d -p 6379:6379 redis:latest
```

### Opción B: Localmente
```bash
# macOS con Homebrew
brew install redis
redis-server

# Linux
sudo apt-get install redis-server
redis-server

# Windows
# Descarga desde https://github.com/microsoftarchive/redis/releases
```

## 3️⃣ Ejecutar el Asistente

```bash
python -m scripts.cli.main
```

## 📝 Archivo .env

```
OPENAI_API_KEY=sk-your-key-here
REDIS_URL=redis://localhost:6379
MODEL_NAME=gpt-4o-mini
MODEL_TEMPERATURE=0.7
```

## 💬 Uso Básico

```
🏠 ASISTENTE DE HOGAR INTELIGENTE
==================================================

Tú: Soy María, hola
👤 Usuario actual: Maria
Asistente: ¡Hola María! ¿En qué puedo ayudarte?

Tú: Me gusta Python
👤 Usuario actual: Maria
Asistente: Python es un lenguaje excelente...

Tú: Soy Juan
👤 Usuario actual: Juan
Asistente: ¡Hola Juan! ¿Cómo estás?

Tú: ¿De qué hablamos?
👤 Usuario actual: Juan
Asistente: Es la primera vez que nos vemos...

Tú: /salir
👋 ¡Hasta luego!
```

## 🔧 Comandos Disponibles

| Comando | Descripción |
|---------|------------|
| `/historial` | Ver resumen del historial actual |
| `/usuarios` | Listar usuarios activos |
| `/salir` | Terminar la aplicación |

## 📚 Desarrollo

### Usar Makefile (Recomendado)

```bash
# Ver todos los comandos disponibles
make help

# Instalar con dependencias de desarrollo
make install-dev

# Ejecutar tests
make test

# Formatear código
make format

# Verificar código
make lint

# Iniciar Redis con Docker
make redis-up

# Parar Redis
make redis-down
```

### Comandos Manuales

```bash
# Formatear con Black
black scripts tests

# Lint con ruff
ruff check scripts tests

# Tests con pytest
pytest tests/ -v

# Tests con cobertura
pytest tests/ --cov=scripts --cov-report=html
```

## 🐛 Troubleshooting

### Error: Redis connection refused

```bash
# Verificar que Redis está corriendo
redis-cli ping
# Debería responder: PONG

# Si no está corriendo, iniciar:
docker run -p 6379:6379 redis:latest
# O instalar localmente (ver sección 2)
```

### Error: OpenAI API key invalid

```bash
# Verificar que .env existe y tiene la clave correcta
cat .env | grep OPENAI_API_KEY

# Obtener clave en https://platform.openai.com/api-keys
```

### Error: ModuleNotFoundError

```bash
# Asegurar que estamos en el entorno virtual
source .venv/bin/activate

# Reinstalar el paquete
pip install -e .
```

### El asistente no responde

```bash
# 1. Verificar que está configurado un usuario
Tú: Soy Maria

# 2. Si aún no responde, revisar logs
# El error debería aparecer en la consola

# 3. Verificar configuración de OpenAI
cat .env | grep OPENAI
```

## 📖 Próximos Pasos

1. **Lee la documentación completa**: [README.md](README.md)
2. **Revisa ejemplos**: `scripts/examples/example_usage.py`
3. **Comprende la arquitectura**: Secciones en README
4. **Corre los tests**: `pytest tests/ -v`
5. **Contribuye**: Lee [CONTRIBUTING.md](CONTRIBUTING.md)

## 🎯 Primeras Tareas para Aprender

### 1. Entender la detección de usuarios
```bash
python -c "
from scripts.parsers.user_detector import detect_user_from_message

messages = ['Soy María', 'Me llamo Juan', 'Hola']
for msg in messages:
    print(f'{msg} → {detect_user_from_message(msg)}')
"
```

### 2. Verificar modelos
```bash
python -c "
from scripts.models.schemas import Session, Message
from scripts.models.enums import MessageRole

session = Session(user_id='test', user_name='María')
session.add_message(MessageRole.USER, 'Hola')
print(f'Sesión: {session.user_name}')
print(f'Mensajes: {len(session.messages)}')
"
```

### 3. Probar la cadena LangChain
```bash
python -c "
from scripts.chain.builder import build_chat_chain
chain = build_chat_chain()
print('✅ Cadena LangChain construida correctamente')
"
```

## 💡 Tips

- **Tests**: Ejecuta `make test` antes de cada cambio
- **Logs**: El asistente imprime información útil en consola
- **Redis**: Usa `redis-cli` para inspeccionar datos almacenados
- **Prompts**: Personaliza el sistema prompt en `scripts/prompts/system_prompts.py`
- **Modelos**: Cambia el modelo en `.env` (gpt-4, gpt-3.5-turbo, etc.)

## 🤝 Necesitas Ayuda?

- Lee el README.md
- Revisa examples/example_usage.py
- Abre un GitHub Issue
- Consulta la documentación de LangChain

## 🎉 ¡Listo!

Ya tienes un asistente multi-usuario funcionando. ¡Disfrútalo!

```bash
python -m scripts.cli.main
```
