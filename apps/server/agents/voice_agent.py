from agents.base import BaseAgent
from typing import Any, List, Dict, Optional
import os
import time
import httpx
import base64
import uuid

class VoiceAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="VOICE",
            description="Handles Speech-to-Text (STT) and Text-to-Speech (TTS) operations using Sarvam AI for Indian languages."
        )
        self.stt_enabled = False
        self.tts_enabled = True
        self.sarvam_api_key = os.getenv("SARVAM_API_KEY")

    async def _generate_sarvam_tts(self, text: str, language_code: str = "hi-IN") -> Optional[str]:
        if not self.sarvam_api_key:
            print("[VOICE] Missing SARVAM_API_KEY in environment variables.")
            return None

        url = "https://api.sarvam.ai/text-to-speech"
        headers = {
            "api-subscription-key": self.sarvam_api_key,
            "Content-Type": "application/json"
        }
        payload = {
            "inputs": [text],
            "target_language_code": language_code,
            "speaker": "meera",
            "pitch": 0,
            "pace": 1.0,
            "loudness": 1.5,
            "speech_sample_rate": 8000,
            "enable_preprocessing": True,
            "model": "bulbul:v3"
        }

        async with httpx.AsyncClient() as client:
            try:
                response = await client.post(url, headers=headers, json=payload, timeout=30.0)
                response.raise_for_status()
                data = response.json()
                
                # Extract base64 audio
                audios = data.get("audios", [])
                if not audios:
                    print("[VOICE] No audio returned from Sarvam API.")
                    return None
                    
                base64_audio = audios[0]
                audio_bytes = base64.b64decode(base64_audio)
                
                # Save to generated directory
                filename = f"sarvam_{uuid.uuid4().hex}.wav"
                filepath = os.path.join("generated", filename)
                with open(filepath, "wb") as f:
                    f.write(audio_bytes)
                    
                return f"http://localhost:8000/generated/{filename}"
                
            except Exception as e:
                print(f"[VOICE] Error calling Sarvam API: {e}")
                if hasattr(response, "text"):
                    print(f"[VOICE] Response: {response.text}")
                return None

    async def execute(self, task: str, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Processes voice commands or generates voice.
        task is either "stt" or "tts" 
        context contains 'audio_file' or 'text' and 'language_code'
        """
        print(f"[{self.name}] Initiating Voice protocol: {task}")
        context = context or {}
        
        # Determine task type
        task_type = "stt" if ("stt" in task.lower() or "transcribe" in task.lower()) else "tts"
        
        if task_type == "stt":
            time.sleep(1)
            return {
                "agent": self.name,
                "status": "success",
                "message": "Transcribed successfully.",
                "data": {"text": "This is a mock transcription from the Voice Agent."}
            }
            
        elif task_type == "tts":
            text_to_speak = context.get("text", task)
            language_code = context.get("language_code", "")
            
            if not language_code:
                lower_task = task.lower()
                if "hindi" in lower_task: language_code = "hi-IN"
                elif "tamil" in lower_task: language_code = "ta-IN"
                elif "telugu" in lower_task: language_code = "te-IN"
                elif "kannada" in lower_task: language_code = "kn-IN"
                elif "malayalam" in lower_task: language_code = "ml-IN"
                elif "marathi" in lower_task: language_code = "mr-IN"
                elif "bengali" in lower_task: language_code = "bn-IN"
                elif "gujarati" in lower_task: language_code = "gu-IN"
                elif "punjabi" in lower_task: language_code = "pa-IN"
                else: language_code = "hi-IN"
            
            indian_languages = ["hi-IN", "bn-IN", "gu-IN", "kn-IN", "ml-IN", "mr-IN", "or-IN", "pa-IN", "ta-IN", "te-IN", "en-IN"]
            
            if language_code in indian_languages and self.sarvam_api_key:
                print(f"[VOICE] Using Sarvam AI for {language_code}")
                audio_url = await self._generate_sarvam_tts(text_to_speak, language_code)
                if audio_url:
                    return {
                        "agent": self.name,
                        "status": "success",
                        "message": "Speech generated successfully via Sarvam AI.",
                        "data": {"audio_url": audio_url, "text": text_to_speak}
                    }
                else:
                    return {
                        "agent": self.name,
                        "status": "error",
                        "message": "Failed to generate speech with Sarvam AI."
                    }
            else:
                # Fallback mock audio
                time.sleep(1)
                mock_audio_url = "http://localhost:8000/generated/audio.wav"
                return {
                    "agent": self.name,
                    "status": "success",
                    "message": "Speech generated successfully (mock).",
                    "data": {"audio_url": mock_audio_url, "text": text_to_speak}
                }
        
        return {"agent": self.name, "status": "error", "message": "Unknown voice task"}
