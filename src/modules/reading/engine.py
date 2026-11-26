import hashlib
import json
import logging
from typing import Optional
from src.ai.client import GeminiGateway
from src.ai.schemas import (
    KeyVocabularyItem,
    ReadingExerciseDTO,
    ReadingParagraph,
    ReadingQuestion,
)

logger = logging.getLogger(__name__)


READING_SYSTEM_PROMPT = """
You are an expert Cambridge IELTS examiner and CEFR English curriculum designer.
Generate authentic, high-quality Reading comprehension exercises.

Rules:
1. Follow the requested track (IELTS or CEFR) and level precisely.
2. For IELTS: Passage must be 500-750 words, academic or general training style.
3. For CEFR (A1-C2): Length 150-500 words appropriate to the level.
4. Provide 3-5 distinct questions:
   - multiple_choice
   - true_false_not_given / yes_no_not_given
   - gap_fill
5. Each question MUST contain:
   - correct_answer (exact text or option)
   - evidence_quote (verbatim quote from the passage supporting the answer)
   - explanation_uz (clear, concise explanation in Uzbek)
6. Extract 4-6 key vocabulary words with IPA, part of speech, Uzbek translation, and an example sentence.
7. Return strictly valid JSON adhering to the specified schema.
"""


class ReadingEngine:
    def __init__(self, gemini_gateway: Optional[GeminiGateway] = None) -> None:
        self.gateway = gemini_gateway or GeminiGateway()

    @staticmethod
    def calculate_content_hash(track: str, level: str, topic: str) -> str:
        raw = f"reading:{track}:{level}:{topic}".lower().strip()
        return hashlib.sha256(raw.encode()).hexdigest()[:16]

    async def generate_exercise(
        self,
        track: str,
        level: str,
        topic: str = "Technology & Environment",
    ) -> ReadingExerciseDTO:
        prompt = (
            f"Generate a Reading comprehension exercise.\n"
            f"Track: {track}\n"
            f"Level: {level}\n"
            f"Topic: {topic}\n"
        )

        try:
            return await self.gateway.generate_structured(
                prompt=prompt,
                response_model=ReadingExerciseDTO,
                system_instruction=READING_SYSTEM_PROMPT,
                use_pro=False,
            )
        except Exception as e:
            logger.warning(f"AI orqali generatsiya qilinmadi ({e}), offline shablon ishlatiladi.")
            return self._generate_fallback(track, level, topic)

    def _generate_fallback(self, track: str, level: str, topic: str) -> ReadingExerciseDTO:
        """API kalit bo'lmaganda yoki tarmoq uzilganda ishlaydigan mukammal shablon"""
        return ReadingExerciseDTO(
            track=track,
            level=level,
            title="The Future of Smart Cities",
            paragraphs=[
                ReadingParagraph(
                    label="A",
                    text=(
                        "Smart cities utilize Internet of Things (IoT) sensors to collect data and manage assets, "
                        "resources, and services efficiently. This includes data collected from citizens, devices, "
                        "buildings, and assets that is processed and analyzed to monitor and manage traffic and "
                        "transportation systems, power plants, water supply networks, and waste management."
                    ),
                ),
                ReadingParagraph(
                    label="B",
                    text=(
                        "One major benefit of smart city technology is energy conservation. Intelligent streetlights, "
                        "for example, dim when no pedestrians or vehicles are nearby, significantly reducing electricity "
                        "consumption across major metropolitan areas."
                    ),
                ),
            ],
            questions=[
                ReadingQuestion(
                    id="q1",
                    type="true_false_not_given",
                    prompt="Smart streetlights always operate at full brightness throughout the night.",
                    options=["TRUE", "FALSE", "NOT GIVEN"],
                    correct_answer="FALSE",
                    evidence_quote="Intelligent streetlights, for example, dim when no pedestrians or vehicles are nearby",
                    explanation_uz="B paragrafda ko'cha chiroqlari yaqin atrofda hech kim bo'lmaganda xiralashishi va energiya tejashi aytilgan.",
                ),
                ReadingQuestion(
                    id="q2",
                    type="multiple_choice",
                    prompt="What is the primary role of IoT sensors in smart cities?",
                    options=[
                        "To replace human city officials entirely",
                        "To gather data and manage resources efficiently",
                        "To generate electric power directly",
                    ],
                    correct_answer="To gather data and manage resources efficiently",
                    evidence_quote="Smart cities utilize Internet of Things (IoT) sensors to collect data and manage assets, resources, and services efficiently.",
                    explanation_uz="A paragrafda IoT datchiklarining asosiy vazifasi ma'lumot to'plash va resurslarni boshqarish ekani yozilgan.",
                ),
            ],
            key_vocabulary=[
                KeyVocabularyItem(
                    lemma="utilize",
                    part_of_speech="verb",
                    ipa="/ˈjuː.tə.laɪz/",
                    meaning_uz="unumli foydalanmoq, ishlatmoq",
                    example="Smart cities utilize modern sensors to optimize energy.",
                ),
                KeyVocabularyItem(
                    lemma="conservation",
                    part_of_speech="noun",
                    ipa="/ˌkɒn.səˈveɪ.ʃən/",
                    meaning_uz="tejash, asrash, muhofaza qilish",
                    example="Energy conservation is a major global priority.",
                ),
            ],
        )
