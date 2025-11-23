# Guía de Contribución

¡Gracias por tu interés en contribuir al Smart Home Assistant! Esta guía te ayudará a entender cómo puedes contribuir al proyecto.

## Requisitos de Desarrollo

### Setup Local

1. **Fork el repositorio**
2. **Clonar tu fork**
   ```bash
   git clone https://github.com/tu-usuario/smart-home-assistant.git
   cd smart-home-assistant
   ```

3. **Crear entorno virtual**
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

4. **Instalar dependencias de desarrollo**
   ```bash
   make install-dev
   ```

5. **Iniciar Redis** (requerido para tests)
   ```bash
   make redis-up
   ```

## Estructura de Código

- **scripts/configs/** - Configuración y factories
- **scripts/core/** - Lógica principal (usuarios, sesiones, chat)
- **scripts/models/** - Modelos Pydantic
- **scripts/prompts/** - Templates de prompts
- **scripts/parsers/** - Parsers personalizados
- **scripts/storage/** - Capa de persistencia
- **scripts/chain/** - Cadena LangChain
- **scripts/cli/** - Interfaz de comando
- **scripts/utils/** - Utilidades
- **tests/** - Tests unitarios

## Antes de Commitear

### 1. Formateo de Código

Asegurate de formatear tu código con Black:

```bash
make format
```

### 2. Linting

Verifica tu código con ruff:

```bash
make lint
```

### 3. Tests

Todos los cambios deben pasar los tests:

```bash
make test
```

Ejecutar con cobertura:

```bash
make test-cov
```

## Estándares de Código

### Nombres y Convenciones

- **Módulos**: `snake_case` (ej: `user_manager.py`)
- **Clases**: `PascalCase` (ej: `UserManager`)
- **Funciones**: `snake_case` (ej: `get_current_user()`)
- **Constantes**: `UPPER_SNAKE_CASE` (ej: `DEFAULT_TIMEOUT`)

### Docstrings

Usa docstrings en formato Google:

```python
def process_message(self, message: str) -> str:
    """
    Procesa un mensaje del usuario.

    Args:
        message: Mensaje a procesar

    Returns:
        Respuesta del asistente

    Raises:
        RuntimeError: Si no hay usuario establecido
    """
```

### Type Hints

Siempre incluye type hints:

```python
def add_message(self, role: MessageRole, content: str) -> None:
    """Añade un mensaje a la sesión."""
    pass
```

## Commits

### Mensaje de Commit

Sigue esta estructura:

```
<tipo>: <descripción breve>

<descripción detallada (opcional)>

- Punto 1
- Punto 2
```

Tipos comunes:
- `feat`: Nueva característica
- `fix`: Corrección de bug
- `docs`: Cambios en documentación
- `style`: Cambios de formateo (sin lógica)
- `refactor`: Refactorización de código
- `test`: Añadir o mejorar tests
- `chore`: Cambios de configuración

Ejemplo:
```
feat: Añadir soporte para usuarios anónimos

- Permite chat sin identificación
- Historiales temporales en memoria
- Comando /anónimo para iniciar sesión anónima

Cierra #42
```

## Pull Requests

### Descripción

Incluye:

1. **Descripción** - ¿Qué cambia y por qué?
2. **Tipo de cambio** - feat, fix, docs, etc.
3. **Testing** - Cómo probaste los cambios
4. **Checklist**:
   - [ ] Tests pasan
   - [ ] Código formateado con Black
   - [ ] Lint pasa con ruff
   - [ ] Documentación actualizada
   - [ ] Sin secrets o credenciales

### Proceso

1. Crea una rama descriptiva:
   ```bash
   git checkout -b feat/user-authentication
   ```

2. Haz commits atómicos con mensajes claros

3. Push a tu fork:
   ```bash
   git push origin feat/user-authentication
   ```

4. Abre un Pull Request con descripción detallada

## Testing

### Estructura de Tests

Tests deben estar en `tests/` y nombrados como `test_*.py`:

```
tests/
├── test_models.py
├── test_parsers.py
├── test_user_manager.py
└── test_session_manager.py
```

### Escribir Tests

```python
import pytest
from scripts.core.user_manager import UserManager

class TestUserManager:
    """Tests para UserManager."""

    @pytest.fixture
    def user_manager(self):
        """Fixture para UserManager."""
        return UserManager(mock_session_store)

    def test_user_creation(self, user_manager):
        """Verifica que se puede crear un usuario."""
        user_manager.set_current_user("María")
        assert user_manager.get_current_user_name() == "María"
```

### Cobertura

Mantén la cobertura de código alta:

```bash
make test-cov
# Abre htmlcov/index.html para ver el reporte
```

## Reportar Bugs

Usa GitHub Issues con esta plantilla:

```markdown
## Descripción del bug

[Descripción clara del problema]

## Pasos para reproducir

1. Paso 1
2. Paso 2
3. Paso 3

## Comportamiento esperado

[Qué debería pasar]

## Comportamiento actual

[Qué está pasando]

## Entorno

- Python: 3.11+
- Redis: 7.0+
- LangChain: 0.3.0+
- OS: [Tu SO]
```

## Reportar Vulnerabilidades de Seguridad

⚠️ **NO** reportes vulnerabilidades en GitHub Issues.

Envía un email a [email de seguridad] con detalles.

## Convenciones de Documentación

### Archivo README

Mantén actualizado el README cuando hagas cambios públicos.

### Docstrings de Módulo

```python
"""
Descripción breve del módulo.

Descripción más detallada si es necesario.
"""
```

### Ejemplos en Código

Incluye ejemplos en docstrings complejos:

```python
def detect_user_from_message(message: str) -> Optional[str]:
    """
    Detecta si el usuario se identifica en su mensaje.

    Examples:
        >>> detect_user_from_message("Soy María")
        'Maria'

        >>> detect_user_from_message("Hola")
        None
    """
```

## Mejoras Sugeridas

- 🎯 Mejor detección de usuarios con NLP
- 📊 Dashboard de administración
- 🔐 Autenticación de usuarios
- 🌐 API REST con FastAPI
- 📈 Análisis de conversaciones
- 🔄 Sincronización multi-dispositivo

## Preguntas

Si tienes preguntas, abre una Discussion o un GitHub Issue.

¡Gracias por contribuir! 🚀
