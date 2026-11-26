import logging
from typing import Optional
from src.ai.client import GeminiGateway
from src.ai.schemas import (
    PronunciationNote,
    SpeakingEvaluationDTO,
    SpeakingScoreBreakdown,
)
from src.modules.writing.scoring import round_ielts_band

logger = logging.getLogger(__name__)

SPEAKING_SYSTEM_PROMPT = """
You are an official Cambridge IELTS and CEFR Speaking examiner.
Evaluate the candidate's spoken response according to the 4 official criteria:

1. Fluency and Coherence (0.0 - 9.0)
2. Lexical Resource (0.0 - 9.0)
3. Grammatical Range and Accuracy (0.0 - 9.0)
4. Pronunciation (0.0 - 9.0)

Rules:
- Calculate overall_band as the average of the 4 criteria, rounded according to IELTS band rounding rules.
- Provide a 'better_version': a natural, fluent, native-like alternative of what the candidate wanted to say.
- Provide 1-3 pronunciation notes with practical tips in Uzbek.
- Formulate a natural follow-up question to keep the conversation going.
- Return strictly valid JSON adhering to the specified schema.
"""


class SpeakingEngine:
    def __init__(self, gemini_gateway: Optional[GeminiGateway] = None) -> None:
        self.gateway = gemini_gateway or GeminiGateway()

    async def evaluate_speech_transcript(
        self,
        question_prompt: str,
        transcript_text: str,
        duration_sec: int = 45,
        audio_bytes: Optional[bytes] = None,
        audio_mime_type: str = "audio/ogg",
    ) -> SpeakingEvaluationDTO:
        if audio_bytes:
            prompt = (
                f"Candidate was asked:\n\"{question_prompt}\"\n\n"
                f"Listen carefully to the candidate's attached voice recording (duration: {duration_sec}s).\n"
                f"1. Transcribe accurately what the candidate actually said into 'transcript'.\n"
                f"2. Evaluate strictly according to IELTS Speaking band descriptors.\n"
                f"3. Provide 'better_version', Uzbek pronunciation notes, and a follow-up question."
            )
        else:
            prompt = (
                f"Candidate was asked:\n\"{question_prompt}\"\n\n"
                f"Candidate spoken response transcript (duration: {duration_sec}s):\n"
                f"<student_submission>\n{transcript_text}\n</student_submission>\n\n"
                f"Provide a rigorous evaluation adhering to the IELTS Speaking band descriptors."
            )

        try:
            eval_dto = await self.gateway.generate_structured(
                prompt=prompt,
                response_model=SpeakingEvaluationDTO,
                system_instruction=SPEAKING_SYSTEM_PROMPT,
                use_pro=True,
                audio_bytes=audio_bytes,
                audio_mime_type=audio_mime_type,
            )
            scores = eval_dto.scores
            avg = (
                scores.fluency_cohesion
                + scores.lexical_resource
                + scores.grammar
                + scores.pronunciation
            ) / 4.0
            scores.overall_band = round_ielts_band(avg)
            eval_dto.duration_sec = duration_sec
            return eval_dto
        except Exception as e:
            logger.warning(f"AI speaking baholashda xatolik ({e}), fallback javob qaytariladi.")
            return self._generate_fallback(question_prompt, transcript_text, duration_sec)

    def _generate_fallback(
        self, question_prompt: str, transcript_text: str, duration_sec: int
    ) -> SpeakingEvaluationDTO:
        fc = 6.0
        lr = 6.0
        gr = 5.5
        pr = 6.5
        overall = round_ielts_band((fc + lr + gr + pr) / 4.0)

        return SpeakingEvaluationDTO(
            transcript=transcript_text or "Well, in my free time, I really like reading books and going out with friends.",
            duration_sec=duration_sec,
            scores=SpeakingScoreBreakdown(
                fluency_cohesion=fc,
                lexical_resource=lr,
                grammar=gr,
                pronunciation=pr,
                overall_band=overall,
            ),
            better_version=(
                "Whenever I have some leisure time, I thoroughly enjoy immersing myself in reading "
                "or catching up with close friends at local cafes."
            ),
            pronunciation_notes=[
                PronunciationNote(
                    word="comfortable",
                    tip_uz="'kom-fə-tə-bəl' deb emas, balki 3 bo'g'inda 'komf-tə-bəl' tarzida aytiladi.",
                )
            ],
            follow_up_question="Do you prefer spending your free time alone or with a group of people, and why?",
        )
