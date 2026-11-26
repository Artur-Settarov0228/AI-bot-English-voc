import json
import logging
from typing import Any, Optional, Type, TypeVar
from pydantic import BaseModel
from src.config.settings import settings

logger = logging.getLogger(__name__)

T = TypeVar("T", bound=BaseModel)

FALLBACK_MODELS = (
    "gemini-3-flash-preview",
    "gemini-3.8-flash",
    "gemini-flash-latest",
)


class GeminiGateway:
    def __init__(self, api_key: Optional[str] = None) -> None:
        self.api_key = api_key or settings.GEMINI_API_KEY
        self.fast_model = settings.GEMINI_MODEL_FAST
        self.pro_model = settings.GEMINI_MODEL_PRO
        self._client: Any = None

    def _get_client(self) -> Any:
        if self._client is None:
            from google import genai
            from google.genai import types

            self._client = genai.Client(
                api_key=self.api_key,
                http_options=types.HttpOptions(timeout=30000),
            )
        return self._client

    def _candidate_models(self, use_pro: bool) -> list[str]:
        primary = self.pro_model if use_pro else self.fast_model
        candidates = [primary, *FALLBACK_MODELS]
        # Tartibni saqlagan holda dublikatlarni olib tashlash
        return list(dict.fromkeys(candidates))

    async def generate_structured(
        self,
        prompt: str,
        response_model: Type[T],
        system_instruction: Optional[str] = None,
        use_pro: bool = False,
        audio_bytes: Optional[bytes] = None,
        audio_mime_type: str = "audio/ogg",
    ) -> T:
        """
        Gemini orqali (matn yoki audio+matn) structured JSON chiqarish va Pydantic modeliga parse qilish.
        Model band bo'lsa (404/429/503) zaxira modellarga avtomatik o'tadi.
        """
        if not self.api_key:
            logger.warning("GEMINI_API_KEY sozlanmagan. So'rov fallback rejimida ishlaydi.")
            raise ValueError("GEMINI_API_KEY sozlanmagan.")

        from google.genai import types

        client = self._get_client()
        contents: Any = prompt
        if audio_bytes:
            contents = [
                types.Part.from_bytes(data=audio_bytes, mime_type=audio_mime_type),
                prompt,
            ]

        config = types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=response_model,
            system_instruction=system_instruction,
            temperature=0.3,
        )

        last_error: Optional[Exception] = None
        for model_name in self._candidate_models(use_pro):
            try:
                response = await client.aio.models.generate_content(
                    model=model_name,
                    contents=contents,
                    config=config,
                )
                data = json.loads(response.text)
                return response_model.model_validate(data)
            except Exception as e:
                last_error = e
                logger.warning(f"Gemini model '{model_name}' xatosi: {e}")

        logger.error(f"Barcha Gemini modellari xato qaytardi: {last_error}")
        assert last_error is not None
        raise last_error
