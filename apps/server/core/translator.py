import os
import httpx

class SarvamTranslator:
    """
    Translates text between Indian languages and English using the Sarvam AI Translate API.
    Supports auto-detection of the source language.
    """

    SUPPORTED_LANGUAGES = [
        "hi-IN", "bn-IN", "gu-IN", "kn-IN", "ml-IN", "mr-IN",
        "od-IN", "pa-IN", "ta-IN", "te-IN", "as-IN", "ur-IN",
        "en-IN"
    ]

    def __init__(self):
        self.api_key = os.getenv("SARVAM_API_KEY")
        self.translate_url = "https://api.sarvam.ai/translate"

    async def translate(self, text: str, source_lang: str = "auto", target_lang: str = "en-IN") -> dict:
        """
        Translates text from source_lang to target_lang.
        Returns dict with 'translated_text' and 'detected_language'.
        """
        if not self.api_key:
            return {"translated_text": text, "detected_language": source_lang, "error": "No API key"}

        headers = {
            "api-subscription-key": self.api_key,
            "Content-Type": "application/json"
        }
        payload = {
            "input": text,
            "source_language_code": source_lang,
            "target_language_code": target_lang,
            "model": "mayura:v1",
            "enable_preprocessing": True
        }

        async with httpx.AsyncClient() as client:
            try:
                response = await client.post(
                    self.translate_url, headers=headers, json=payload, timeout=30.0
                )
                response.raise_for_status()
                data = response.json()
                return {
                    "translated_text": data.get("translated_text", text),
                    "detected_language": data.get("source_language_code", source_lang)
                }
            except Exception as e:
                print(f"[SarvamTranslator] Error: {e}")
                return {"translated_text": text, "detected_language": source_lang, "error": str(e)}

    async def to_english(self, text: str) -> dict:
        """Auto-detect Indian language and translate to English."""
        return await self.translate(text, source_lang="auto", target_lang="en-IN")

    async def from_english(self, text: str, target_lang: str = "hi-IN") -> dict:
        """Translate English text to a target Indian language."""
        return await self.translate(text, source_lang="en-IN", target_lang=target_lang)
