# DEBUGGING PROMPT

Quyidagi xato yoki nosozlikni tizimli ravishda aniqlang va tuzating:

## Muammo Tavsifi
`<XATO_YOKI_LOG>`

## Tekshiruv Qadamlari
1. Xatoni qayta ishlab chiqing (minimal test yoki log tahlili orqali).
2. Muammo qaysi qatlamda ekanini aniqlang: `Telegram Bot` / `Service` / `Gemini API` / `PostgreSQL` / `Redis` / `Payment Webhook`.
3. Root cause ni toping (simptomni emas, asl sababni tuzating).
4. Tuzatish kiritilgandan keyin regression test yozing (`tests/`).
5. Barcha testlar va linterni ishga tushirib, xato bartaraf etilganini tasdiqlang.
6. Muhim saboq yoki o‘zgarish bo‘lsa `implementation/CHANGELOG.md` ga qo‘shing.
