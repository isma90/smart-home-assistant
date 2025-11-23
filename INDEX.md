# 📑 Índice de Documentación y Archivos

## 🚀 Inicio Rápido

- **[QUICKSTART.md](QUICKSTART.md)** - Tendrás el asistente corriendo en 5 minutos
- **[README.md](README.md)** - Documentación completa (800+ líneas)

## 📚 Documentación Técnica

- **[ARCHITECTURE.md](ARCHITECTURE.md)** - Diseño técnico, patrones y flujos
- **[CONTRIBUTING.md](CONTRIBUTING.md)** - Guía para contribuidores
- **[RESUMEN_PROYECTO.md](RESUMEN_PROYECTO.md)** - Resumen ejecutivo

## 🗂️ Estructura de Código

### Core (Lógica Principal)
```
scripts/core/
├── chat_engine.py          # Orquestador principal
├── user_manager.py         # Detección y gestión de usuarios
└── session_manager.py      # Gestión de sesiones
```

### Storage (Persistencia)
```
scripts/storage/
├── redis_client.py         # Cliente Redis (singleton)
└── session_store.py        # CRUD de sesiones
```

### Models (Datos)
```
scripts/models/
├── schemas.py              # Pydantic: Message, User, Session
└── enums.py                # MessageRole enum
```

### LangChain Integration
```
scripts/chain/
└── builder.py              # Constructor de cadenas

scripts/prompts/
├── system_prompts.py       # Instrucciones del asistente
└── templates.py            # Templates de LangChain
```

### Parsers (Análisis)
```
scripts/parsers/
├── user_detector.py        # Parser para detectar usuarios
└── response_parser.py      # Parser de respuestas
```

### Configuration
```
scripts/configs/
├── config.py               # Settings desde .env
├── llm_factory.py          # Factory para ChatOpenAI
└── langfuse.py             # Observabilidad (opcional)
```

### CLI (Interfaz)
```
scripts/cli/
└── main.py                 # Loop interactivo del usuario
```

### Utilidades
```
scripts/utils/
└── io_utils.py             # Formateo Rich para terminal

scripts/examples/
└── example_usage.py        # Scripts de demostración
```

## 🧪 Tests

```
tests/
├── test_parsers.py         # 8 test cases (detección de usuarios)
├── test_models.py          # 5 test cases (modelos)
└── test_user_manager.py    # 7 test cases (gestión de usuarios)
```

Ejecutar: `pytest tests/ -v`

## ⚙️ Configuración

```
.env.example                # Template de variables de entorno
pyproject.toml              # Configuración del proyecto
requirements.txt            # Dependencias
Makefile                    # Tareas comunes
ruff.toml                   # Configuración de linter
pytest.ini                  # Configuración de tests
.gitignore                  # Git ignore rules
```

## 📖 Flujos Principales

### Flujo de Conversación
1. Usuario escribe mensaje
2. UserManager detecta si se identifica
3. SessionManager carga historial
4. ChatEngine invoca cadena LangChain
5. Respuesta se guarda en Redis

**Archivo**: `scripts/core/chat_engine.py:process_message()`

### Detección de Usuario
Patrones soportados:
- "Soy María"
- "Me llamo Juan"
- "I'm Tom"
- "My name is Alice"

**Archivo**: `scripts/parsers/user_detector.py`

### Almacenamiento en Redis
Claves:
- `session:{user_id}:messages` → Array de mensajes
- `user:{user_id}` → Metadata del usuario

**Archivo**: `scripts/storage/session_store.py`

## 🔧 Desarrollo

### Instalar
```bash
pip install -e .           # Instalación básica
pip install -e ".[dev]"    # Con herramientas de desarrollo
# O: make install-dev
```

### Tests
```bash
pytest tests/ -v                    # Ejecutar todos
pytest tests/test_parsers.py -v    # Solo un archivo
make test                           # Usando Makefile
make test-cov                       # Con cobertura
```

### Calidad de Código
```bash
make lint       # Verificar con Ruff
make format     # Formatear con Black
```

### Ejecutar
```bash
python -m scripts.cli.main    # CLI principal
make run                      # Usando Makefile
python scripts/examples/example_usage.py  # Ejemplos
```

## 📊 Estadísticas del Proyecto

- **Python files**: 25
- **Test files**: 3
- **Doc files**: 6
- **Config files**: 7
- **Lines of code**: ~2,500
- **Classes**: 8 principales
- **Functions**: 30+
- **Test cases**: 20+

## 🎯 Puntos Clave de Aprendizaje

### LangChain
- ChatPromptTemplate y composición
- MessagesPlaceholder para contexto dinámico
- OutputParser personalizado
- Cadenas compiladas (prompt | llm)

Ver: `scripts/chain/builder.py` y `scripts/prompts/templates.py`

### Python Avanzado
- Type hints exhaustivos
- Pydantic para validación
- Factory pattern
- Singleton pattern con decorators
- Dataclasses y enums

Ver: `scripts/models/` y `scripts/configs/`

### Arquitectura
- Separación de responsabilidades
- Inyección de dependencias
- Bajo acoplamiento
- Diseño modular

Ver: `scripts/core/`

### Redis
- Persistencia de sesiones
- JSON serialización
- Operaciones CRUD
- Claves estructuradas

Ver: `scripts/storage/session_store.py`

## 🔗 Referencias Externas

- [LangChain Documentation](https://python.langchain.com/)
- [OpenAI API Reference](https://platform.openai.com/docs/)
- [Redis Documentation](https://redis.io/documentation)
- [Pydantic Documentation](https://docs.pydantic.dev/)
- [Pytest Documentation](https://docs.pytest.org/)

## ❓ Preguntas Frecuentes

**P: ¿Cómo cambiar el modelo de LLM?**
R: Edita `.env` con `MODEL_NAME=gpt-4` o implementa otro modelo en `scripts/configs/llm_factory.py`

**P: ¿Cómo añadir una nueva feature?**
R: Lee [CONTRIBUTING.md](CONTRIBUTING.md) para el proceso completo

**P: ¿Cómo hacer el proyecto más rápido?**
R: Ver sección "Performance" en [ARCHITECTURE.md](ARCHITECTURE.md)

**P: ¿Cómo llevar a producción?**
R: Ver sección "Para Producción" en [QUICKSTART.md](QUICKSTART.md)

**P: ¿Dónde empieza la lectura de código?**
R: Comienza en `scripts/cli/main.py` y sigue hacia `scripts/core/chat_engine.py`

## 📝 Roadmap (Futuras Mejoras)

- [ ] API REST (FastAPI)
- [ ] Dashboard web
- [ ] Embeddings y búsqueda semántica
- [ ] Soporte multi-LLM
- [ ] MongoDB como alternativa
- [ ] Autenticación de usuarios
- [ ] Análisis de conversaciones
- [ ] Webhooks

## 🚀 Próximos Pasos

1. **Principiante**: Lee [QUICKSTART.md](QUICKSTART.md)
2. **Intermedio**: Revisa [ARCHITECTURE.md](ARCHITECTURE.md)
3. **Avanzado**: Contribuye según [CONTRIBUTING.md](CONTRIBUTING.md)
4. **Extensión**: Crea rama y añade features

## 📞 Soporte

- 📖 Documentación: Este INDEX + archivos .md
- 💡 Ejemplos: `scripts/examples/example_usage.py`
- 🧪 Tests: `tests/` (aprender por ejemplos)
- 📚 Docstrings: En cada archivo Python

---

**Última actualización**: 23 de Noviembre, 2024
**Versión**: 0.1.0
**Estado**: Production Ready
