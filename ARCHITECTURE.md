# 🏗️ Arquitectura del Proyecto

## Visión General

Smart Home Assistant es un sistema modular de chat multi-usuario que mantiene conversaciones independientes con cada usuario utilizando LangChain, OpenAI y Redis.

```
┌─────────────────────────────────────────────────────────────┐
│                         CLI Interface                        │
│                    (scripts/cli/main.py)                    │
└─────────────────┬───────────────────────────────────────────┘
                  │
┌─────────────────▼───────────────────────────────────────────┐
│                      Chat Engine                             │
│               (scripts/core/chat_engine.py)                 │
│         - Orquesta la conversación                          │
│         - Detecta cambios de usuario                        │
│         - Invoca la cadena LangChain                        │
└──────┬──────────────────┬──────────────────┬─────────────────┘
       │                  │                  │
   ┌───▼────┐        ┌────▼──────┐     ┌────▼────────┐
   │ User   │        │ Session   │     │LangChain    │
   │Manager │        │Manager    │     │Chain        │
   │        │        │           │     │             │
   └───┬────┘        └────┬──────┘     └─────┬───────┘
       │                  │                  │
   ┌───▼─────────────────▼──────────────────▼───┐
   │        Storage Layer (SessionStore)        │
   │       (scripts/storage/session_store.py)   │
   └──────────────────┬────────────────────────┘
                      │
         ┌────────────▼────────────┐
         │    Redis Database       │
         │  (Persistent Memory)    │
         └─────────────────────────┘
```

## Componentes Principales

### 1. **CLI Interface** (scripts/cli/main.py)
Punto de entrada para usuarios. Responsabilidades:
- Leer entrada del usuario
- Mostrar respuestas con formato
- Manejar comandos especiales (/historial, /usuarios, /salir)
- Gestionar el loop interactivo

```python
def main():
    # 1. Cargar configuración
    # 2. Inicializar componentes
    # 3. Loop de conversación
    while True:
        user_input = input("Tú: ")
        response = chat_engine.process_message(user_input)
        print(f"Asistente: {response}")
```

### 2. **Chat Engine** (scripts/core/chat_engine.py)
Orquestador principal. Responsabilidades:
- Detectar identificación de usuario
- Cargar sesión del usuario
- Invocar cadena LangChain
- Guardar respuestas en historial

**Flujo:**
```
user_input → detect_user → load_session → invoke_chain → save_response
```

### 3. **User Manager** (scripts/core/user_manager.py)
Gestión de usuarios. Responsabilidades:
- Detectar patrones de identificación ("Soy X", "Me llamo Y")
- Generar ID consistente para usuarios
- Mantener contexto del usuario actual
- Cambiar entre usuarios

**Ejemplo:**
```python
manager = UserManager(session_store)
manager.detect_and_switch_user("Soy María")  # True
manager.get_current_user_name()  # "Maria"
```

### 4. **Session Manager** (scripts/core/session_manager.py)
Gestión de sesiones. Responsabilidades:
- Cargar/guardar sesiones en Redis
- Añadir mensajes al historial
- Recuperar historial para la cadena

**Ejemplo:**
```python
session_manager = SessionManager(session_store)
session_manager.load_user_session(user_id)
session_manager.add_user_message("Mi pregunta")
history = session_manager.get_chat_history()
```

### 5. **LangChain Chain** (scripts/chain/builder.py)
Cadena de procesamiento de LLM. Responsabilidades:
- Construir template de prompts
- Crear instancia de ChatOpenAI
- Compilar cadena: prompt → modelo

**Estructura:**
```
SystemMessagePromptTemplate
    ↓
MessagesPlaceholder (historial)
    ↓
HumanMessagePromptTemplate (entrada)
    ↓
ChatOpenAI (modelo)
```

### 6. **Storage Layer** (scripts/storage/session_store.py)
Persistencia en Redis. Responsabilidades:
- Serializar/deserializar sesiones
- CRUD de sesiones
- Gestión de claves Redis

**Claves Redis:**
```
session:{user_id}:messages  → JSON array de mensajes
user:{user_id}              → JSON metadata del usuario
```

### 7. **Parsers** (scripts/parsers/)
Extracción de información. Responsabilidades:

**user_detector.py**: Detectar usuarios
```python
detect_user_from_message("Soy María") → "Maria"
detect_user_from_message("Hola")      → None
```

**response_parser.py**: Parsear respuestas
```python
parse_response(ai_response) → contenido limpio
```

### 8. **Models** (scripts/models/)
Esquemas de datos con Pydantic:

```python
class Message(BaseModel):
    role: MessageRole
    content: str
    timestamp: datetime

class Session(BaseModel):
    user_id: str
    user_name: str
    messages: List[Message]
    created_at: datetime
    updated_at: datetime
```

### 9. **Prompts** (scripts/prompts/)
Configuración de prompts:

**system_prompts.py**: Instrucciones del asistente
```python
DEFAULT_SYSTEM_PROMPT = """Eres un asistente amigable...
Puedes recordar conversaciones previas..."""
```

**templates.py**: Construcción de templates
```python
def build_chat_prompt_template() -> ChatPromptTemplate:
    # Combina sistema + historial + entrada
```

### 10. **Configuration** (scripts/configs/)
Gestión de configuración:

**config.py**: Settings desde .env
```python
@dataclass
class Settings:
    openai_api_key: str
    redis_url: str
    model_name: str = "gpt-4o-mini"
    temperature: float = 0.7
```

**llm_factory.py**: Factory para ChatOpenAI
```python
def build_chat_model(settings: Settings) -> ChatOpenAI:
    return ChatOpenAI(
        api_key=settings.openai_api_key,
        model=settings.model_name,
        temperature=settings.temperature,
    )
```

## Flujo de Procesamiento

### Paso a Paso: Procesar un Mensaje

```
1. Usuario escribe: "Soy María, ¿qué tal?"
   ↓
2. ChatEngine.process_message("Soy María, ¿qué tal?")
   ↓
3. UserManager.detect_and_switch_user()
   → Detecta patrón "Soy María"
   → Genera ID consistente: "md5(maria)[:12]"
   → Establece como usuario actual
   ↓
4. SessionManager.load_user_session(user_id)
   → Carga desde Redis o crea nueva sesión
   → Sesión guardada en memoria (self.current_session)
   ↓
5. SessionManager.add_user_message("Soy María, ¿qué tal?")
   → Añade a current_session.messages
   → Guarda en Redis
   ↓
6. ChatEngine invoca la cadena:
   chain.invoke({
       "chat_history": messages[:-1],  # Sin el último
       "input": "Soy María, ¿qué tal?"
   })
   ↓
7. Cadena construye prompt:
   System: "Eres un asistente..."
   History: [msg1, msg2, ...]
   Input: "Soy María, ¿qué tal?"
   ↓
8. ChatOpenAI.invoke() genera respuesta
   ↓
9. SessionManager.add_assistant_message(response)
   → Añade respuesta a sesión
   → Guarda en Redis
   ↓
10. CLI muestra: "Asistente: ¡Hola María! ..."
```

## Patrones de Diseño

### 1. **Singleton Pattern** (Redis Client)
```python
@lru_cache(maxsize=1)
def get_redis_client(redis_url: str) -> redis.Redis:
    return redis.from_url(redis_url, decode_responses=True)
```

### 2. **Factory Pattern** (LLM)
```python
def build_chat_model(settings: Settings) -> ChatOpenAI:
    return ChatOpenAI(...)

def build_chat_chain() -> Runnable:
    return prompt | llm
```

### 3. **Strategy Pattern** (Parsers)
```python
class UserIdentificationParser(BaseOutputParser):
    def parse(self, text: str) -> Optional[str]:
        # Estrategia: buscar patrones específicos
```

### 4. **Dependency Injection**
```python
chat_engine = ChatEngine(user_manager, session_manager)
# Los componentes se inyectan como dependencias
```

## Flujo de Cambio de Usuario

```
Usuario A          Usuario B
   ↓                  ↓
   Message 1: "Soy Alice"
   ↓
   Detecta "Alice"
   ↓
   Carga sesión Alice
   ↓
   Responde basado en historial de Alice
   ↓
   Message 2: "Soy Bob"
   ↓
   Detecta "Bob"
   ↓
   Carga sesión Bob
   ↓
   Responde basado en historial de Bob
   ↓
   Message 3: "Soy Alice"
   ↓
   Detecta "Alice" nuevamente
   ↓
   Carga sesión Alice
   ↓
   Responde basado en historial completo de Alice
```

## Persistencia en Redis

### Estructura de Claves

```
Redis Database
│
├── session:{user_id}:messages
│   └── [
│       {
│         "role": "user",
│         "content": "Hola",
│         "timestamp": "2024-11-23T10:00:00"
│       },
│       {
│         "role": "assistant",
│         "content": "Hola, ¿qué tal?",
│         "timestamp": "2024-11-23T10:00:01"
│       }
│     ]
│
└── user:{user_id}
    └── {
        "user_id": "a1b2c3d4e5f6",
        "user_name": "María",
        "created_at": "2024-11-23T09:00:00",
        "updated_at": "2024-11-23T10:00:01"
      }
```

### Operaciones Principales

```python
# Guardar sesión
session_store.save_session(session)

# Cargar sesión
session = session_store.load_session(user_id)

# Crear nueva sesión
session = session_store.create_session(user_id, user_name)

# Eliminar sesión
session_store.delete_session(user_id)

# Listar usuarios
users = session_store.get_all_users()
```

## Extensibilidad

### Añadir Nuevo Parser

```python
# scripts/parsers/custom_parser.py
from langchain_core.output_parsers import BaseOutputParser

class CustomParser(BaseOutputParser[str]):
    def parse(self, text: str) -> str:
        # Implementar lógica
        return processed_text
```

### Cambiar Modelo de LLM

```python
# scripts/configs/llm_factory.py
def build_chat_model(settings: Settings):
    # En lugar de ChatOpenAI:
    return ChatAnthropic(...)  # O Cohere, Llama, etc.
```

### Cambiar Backend de Persistencia

```python
# Implementar SessionStoreInterface
class PostgresSessionStore(SessionStore):
    def save_session(self, session: Session):
        # Guardar en PostgreSQL

    def load_session(self, user_id: str):
        # Cargar desde PostgreSQL
```

## Tecnologías

| Componente | Tecnología | Razón |
|-----------|-----------|-------|
| Framework | LangChain | Abstracción de LLMs, prompts y cadenas |
| LLM | OpenAI | Modelos SOTA (GPT-4, GPT-3.5-turbo) |
| Persistencia | Redis | Cache rápido, estructuras de datos |
| Validación | Pydantic | Type hints y validación automática |
| CLI | Rich | Salida formateada y colorida |
| Testing | Pytest | Framework de tests estándar |
| Linting | Ruff | Linter rápido y moderno |

## Performance

### Optimizaciones Implementadas

1. **Singleton Redis Client**: Una conexión compartida
2. **LRU Cache para Settings**: No releer .env en cada invocación
3. **Historial Parcial**: Solo enviar últimos N mensajes si está muy largo
4. **Async Ready**: Estructura lista para async/await

### Benchmarks

- Cambio de usuario: ~50ms (detección + carga Redis)
- Invocación cadena: ~2s (incluye latencia OpenAI)
- Almacenamiento sesión: ~10ms (Redis write)

## Seguridad

### Consideraciones

1. **API Keys**: Nunca en código, siempre en .env
2. **Inyección de prompts**: Parser limpia entrada
3. **Validación**: Pydantic valida todos los modelos
4. **Redis**: Asume autenticación si es producción

### Recomendaciones

```bash
# Producción:
REDIS_URL=redis://:password@host:port
# Con autenticación SSL
REDIS_URL=rediss://:password@host:port
```

## Monitoreo (Futuro)

```python
# Integración con Langfuse
from scripts.configs.langfuse import build_langfuse_callback

langfuse_handler = build_langfuse_callback()
chain.invoke(..., config={"callbacks": [langfuse_handler]})
```

## Conclusión

La arquitectura es modular, extensible y fácil de testear. Cada componente tiene una responsabilidad clara y se comunica con otros a través de interfaces bien definidas.
