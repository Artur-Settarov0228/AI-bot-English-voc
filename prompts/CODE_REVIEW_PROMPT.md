# CODE REVIEW PROMPT

Quyidagi o‘zgarishlarni (`git diff` yoki ko‘rsatilgan fayllarni) senior muhandis sifatida ko‘rib chiqing:

## Tekshiruv Yo‘nalishlari
1. **Arxitektura**: Transport (`bot/`), biznes-logika (`services/`), AI (`ai/`) va DB (`db/`) qatlamlari aralashib ketmaganmi? (`docs/02_SYSTEM_ARCHITECTURE.md`)
2. **Kontraktlar va Sxemalar**: DTO va Gemini JSON javoblari `docs/14_API_AND_DATA_CONTRACTS.md` ga mosmi?
3. **Xavfsizlik**: Secret leak, webhook imzosi, to‘lov idempotency, rate-limit va prompt injection himoyasi bormi? (`docs/09_SECURITY_REQUIREMENTS.md`)
4. **Kod Sifati**: Dublikat mantiq, bloklovchi I/O, yutilgan exceptionlar (`except: pass`) yoki noto‘g‘ri typing bormi? (`docs/13_CODING_STANDARDS.md`)
5. **Testlar**: Edge-case lar va xato holatlari test qilinganmi? (`docs/10_TESTING_STRATEGY.md`)

## Javob Formati
- Topilmalarni `Critical`, `High`, `Medium`, `Low` darajalari bo‘yicha fayl/qator va aniq tuzatish taklifi bilan yozing.
