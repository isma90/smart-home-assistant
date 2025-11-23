# 🏠 Smart Home Assistant - Chat Multi-Usuario

Un asistente de chat inteligente que funciona como los dispositivos Alexa o Google Home, pero con la capacidad de recordar conversaciones individuales con múltiples usuarios. Utiliza LangChain, OpenAI y Redis para proporcionar una experiencia conversacional persistente y personalizada.

## 🎯 Características

- **Detección Automática de Usuarios**: El sistema detecta automáticamente cuándo un usuario se identifica (ej: "Soy María")
- **Múltiples Historiales Independientes**: Cada usuario tiene su propio historial de conversación almacenado en Redis
- **Cambio Dinámico de Usuario**: Los usuarios pueden cambiar entre sesiones sin reiniciar la aplicación
- **Persistencia**: Los historiales se guardan automáticamente en Redis y se recuperan al reiniciar
- **LangChain Integration**: Utiliza templates de prompts, OutputParsers y cadenas de LangChain
- **Arquitectura Modular**: Separación clara de responsabilidades entre componentes
- **Fácil de Testear**: Componentes independientes con tests unitarios

## 🏗️ Estructura del Proyecto

```
smart-home-assistant/
├── scripts/
│   ├── configs/              # Configuración y factories
│   │   ├── config.py         # Settings cargadas desde .env
│   │   ├── llm_factory.py    # Factory para ChatOpenAI
│   │   └── __init__.py
│   │
│   ├── core/                 # Lógica principal
│   │   ├── user_manager.py   # Gestión de usuarios y detección
│   │   ├── session_manager.py # Gestión de sesiones
│   │   ├── chat_engine.py    # Orquestador principal
│   │   └── __init__.py
│   │
│   ├── models/               # Modelos de datos
│   │   ├── schemas.py        # Pydantic models (User, Message, Session)
│   │   ├── enums.py          # Enumeraciones (MessageRole)
│   │   └── __init__.py
│   │
│   ├── prompts/              # Configuración de prompts
│   │   ├── system_prompts.py # Prompts del sistema
│   │   ├── templates.py      # Templates de LangChain
│   │   └── __init__.py
│   │
│   ├── parsers/              # Parsers personalizados
│   │   ├── user_detector.py  # Parser para detectar usuarios
│   │   ├── response_parser.py # Parser de respuestas
│   │   └── __init__.py
│   │
│   ├── storage/              # Capa de almacenamiento
│   │   ├── redis_client.py   # Cliente Redis singleton
│   │   ├── session_store.py  # CRUD de sesiones
│   │   └── __init__.py
│   │
│   ├── chain/                # Cadena de LangChain
│   │   ├── builder.py        # Constructor de cadenas
│   │   └── __init__.py
│   │
│   ├── cli/                  # Interfaz de línea de comandos
│   │   ├── main.py           # Loop interactivo
│   │   └── __init__.py
│   │
│   └── utils/                # Utilidades
│       └── __init__.py
│
├── tests/                    # Tests unitarios
│   ├── test_parsers.py
│   ├── test_models.py
│   ├── test_user_manager.py
│   └── __init__.py
│
├── .env.example              # Variables de entorno de ejemplo
├── .gitignore
├── pyproject.toml            # Configuración del proyecto
└── README.md
```

## 🚀 Instalación

### Requisitos Previos

- Python 3.11+
- Redis running (local o remoto)
- Clave API de OpenAI

### Pasos

1. **Clonar el repositorio**
```bash
git clone <repo-url>
cd smart-home-assistant
```

2. **Crear entorno virtual**
```bash
python -m venv .venv
source .venv/bin/activate  # En Windows: .venv\Scripts\activate
```

3. **Instalar dependencias**
```bash
pip install -e .
# Para desarrollo con tests:
pip install -e ".[dev]"
```

4. **Configurar variables de entorno**
```bash
cp .env.example .env
# Editar .env con tus credenciales
```

Archivo `.env` requerido:
```
OPENAI_API_KEY=sk-your-key-here
REDIS_URL=redis://localhost:6379
MODEL_NAME=gpt-4o-mini
MODEL_TEMPERATURE=0.7
```

5. **Iniciar Redis**
```bash
# Usando Docker
docker run -p 6379:6379 redis:latest

# O si tienes Redis instalado localmente
redis-server
```

## 🎮 Uso

### Ejecutar el Asistente

```bash
python -m scripts.cli.main
```

### Ejemplo de Interacción

```
🏠 ASISTENTE DE HOGAR INTELIGENTE - Multi-Usuario
======================================================================
Bienvenido. Soy tu asistente personal. Puedo recordar nuestras conversaciones anteriores.
¿Cómo puedo ayudarte hoy?

Tú: Soy María, hola
👤 Usuario actual: Maria
Asistente: ¡Hola María! Encantado de conocerte. ¿En qué puedo ayudarte hoy?

Tú: Me gusta la programación
👤 Usuario actual: Maria
Asistente: ¡Qué interesante! La programación es una habilidad valiosa...

Tú: /historial
📜 Tengo 4 mensajes en el historial con Maria.

Tú: Soy Juan, hola
👤 Usuario actual: Juan
Asistente: ¡Hola Juan! Bienvenido de vuelta. ¿Qué necesitas?

Tú: ¿De qué hemos hablado?
👤 Usuario actual: Juan
Asistente: Es la primera conversación que tenemos...

Tú: /usuarios
👥 Usuarios con sesiones activas:
   • Maria
   • Juan

Tú: /salir
👋 ¡Hasta luego!
```

### Comandos Disponibles

- `/historial` - Ver resumen del historial del usuario actual
- `/usuarios` - Listar todos los usuarios con sesiones activas
- `/salir` - Terminar la aplicación

## 🧪 Tests

Ejecutar todos los tests:
```bash
pytest
```

Con cobertura:
```bash
pytest --cov=scripts tests/
```

Tests incluidos:
- `test_parsers.py` - Detección de usuarios
- `test_models.py` - Modelos Pydantic
- `test_user_manager.py` - Gestión de usuarios

## 📋 Flujo Técnico

### 1. Procesamiento de un Mensaje

```
Usuario escribe: "Soy María"
         ↓
UserManager detecta patrón "Soy X"
         ↓
Carga sesión de María desde Redis
         ↓
SessionManager añade mensaje a historial
         ↓
ChatEngine invoca cadena LangChain:
  - SystemPrompt (instrucciones del asistente)
  - Historial completo de María
  - Mensaje actual
         ↓
OpenAI genera respuesta considerando contexto
         ↓
SessionManager guarda respuesta en Redis
         ↓
Asistente muestra respuesta al usuario
```

### 2. Almacenamiento en Redis

Las sesiones se almacenan con esta estructura:

```
session:{user_id}:messages = [
  {"role": "user", "content": "...", "timestamp": "..."},
  {"role": "assistant", "content": "...", "timestamp": "..."},
  ...
]

user:{user_id} = {
  "user_id": "...",
  "user_name": "María",
  "created_at": "...",
  "updated_at": "..."
}
```

## 🔧 Componentes Clave

### ChatEngine (scripts/core/chat_engine.py)
Orquestador principal que:
- Detecta cambios de usuario
- Carga sesiones de Redis
- Invoca la cadena LangChain
- Guarda respuestas

### UserManager (scripts/core/user_manager.py)
Gestiona:
- Detección automática de usuarios
- ID consistente para cada usuario
- Usuario actual activo

### SessionManager (scripts/core/session_manager.py)
Maneja:
- Carga/guarda sesiones
- Historial de mensajes
- Persistencia en Redis

### SessionStore (scripts/storage/session_store.py)
Abstrae:
- Serialización a JSON
- Operaciones CRUD en Redis
- Mapeo de claves

## 📚 Arquitectura de LangChain

El proyecto utiliza:

- **ChatPromptTemplate**: Estructura flexible de prompts
- **MessagesPlaceholder**: Inyección del historial de chat
- **SystemMessagePromptTemplate**: Instrucciones del asistente
- **HumanMessagePromptTemplate**: Entrada del usuario
- **ChatOpenAI**: Modelo de lenguaje
- **OutputParser**: Extracción de respuestas

```python
prompt = ChatPromptTemplate.from_messages([
    SystemMessagePromptTemplate.from_template(SYSTEM_PROMPT),
    MessagesPlaceholder(variable_name="chat_history"),
    HumanMessagePromptTemplate.from_template("{input}"),
])

chain = prompt | llm
response = chain.invoke({
    "chat_history": messages,
    "input": "Tu pregunta"
})
```

## 🎨 Extensiones Futuras

- [ ] Integración con bases de datos NoSQL (MongoDB)
- [ ] API REST con FastAPI
- [ ] Soporte para múltiples modelos de LLM
- [ ] Embeddings y búsqueda semántica
- [ ] Análisis de sentimiento
- [ ] Generación de resúmenes automáticos
- [ ] Dashboard de administración
- [ ] Logging y monitoreo

## 📝 Licencia

MIT

## 👨‍💻 Autor

Desarrollado como parte de un proyecto de aprendizaje de LangChain y LLMs.

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Por favor:

1. Fork el proyecto
2. Crea una rama (`git checkout -b feature/mejora`)
3. Haz commit de cambios (`git commit -am 'Añade mejora'`)
4. Push a la rama (`git push origin feature/mejora`)
5. Abre un Pull Request
