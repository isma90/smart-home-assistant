from langchain_core.output_parsers import BaseOutputParser
from langchain_core.messages import BaseMessage


class SimpleResponseParser(BaseOutputParser[str]):
    """
    Parser simple que extrae el contenido de la respuesta del LLM.
    """

    def parse(self, text: str) -> str:
        """
        Extrae el contenido de texto de la respuesta.

        Args:
            text: Respuesta del LLM

        Returns:
            Contenido de la respuesta
        """
        if isinstance(text, BaseMessage):
            return text.content
        return str(text).strip()

    @property
    def _type(self) -> str:
        return "simple_response"
