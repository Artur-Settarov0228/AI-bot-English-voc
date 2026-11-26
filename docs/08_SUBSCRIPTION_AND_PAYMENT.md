# 08 — Subscription and Payment

## 1. Tariflar Modeli (Freemium)

| Imkoniyat | Free | Pro (Monthly / Yearly) |
| :--- | :--- | :--- |
| Reading / Listening | Kuniga 1 ta mashq | Cheksiz |
| Speaking tahlili | Kuniga 1 ta (maks. 60 soniya) | Cheksiz (3 daqiqagacha + IELTS Mock) |
| Writing tekshiruvi | Haftasiga 2 ta | Cheksiz (batafsil diff + Model Answer) |
| Vocabulary (SRS) | Maks. 50 ta so‘z | Cheksiz + audio talaffuz + AI Cloze |
| AI Teacher shaxsiy rejasi | Asosiy | To‘liq adaptiv reja va haftalik hisobot |

---

## 2. To‘lov Provayderlari va Oqim

Qo‘llab-quvvatlanishi mumkin bo‘lgan provayderlar:
- **O‘zbekiston bozori**: Click, Payme (Telegram Payments yoki Web Checkout)
- **Global**: Telegram Stars, Stripe

### To‘lov Hayot Sikli (Payment State Machine)
1. Foydalanuvchi `/premium` orqali tarif tanlaydi → `payments` jadvalida `pending` yozuv yaratiladi.
2. To‘lov havolasi / Telegram Invoice yuboriladi.
3. Provayderdan webhook / `successful_payment` kelganda:
   - Imzo (`signature` / `secret`) tekshiriladi.
   - `external_tx_id` bo‘yicha **idempotency** tekshiruvi bajariladi (takroriy webhook bo‘lsa qayta faollashtirilmaydi).
   - `payments.status = 'paid'` ga o‘tadi va `subscriptions` jadvalida faol obuna yaratiladi/uzaytiriladi.
4. Obuna muddati tugashidan 2 kun oldin foydalanuvchiga eslatma yuboriladi.
