# O'zbekiston Notarial Palatasi Murojaatlar Boti

Ushbu bot fuqarolardan taklif va shikoyatlarni qabul qilish uchun mo'ljallangan. Loyiha Render'da `Web Service` sifatida `webhook` orqali ishlashga moslashtirilgan, lekin `WEBHOOK_BASE_URL` berilmasa lokal test uchun avtomatik ravishda `polling` rejimida ham ishga tushadi.

## Imkoniyatlar
- O'zbek va rus tillarida ishlaydi
- Murojaatlarni SQLite bazaga yozadi
- Excel faylga eksport qiladi
- 10 daqiqalik spam himoyasi bor
- Asosiy admin foydalanuvchiga bot ichidan javob yubora oladi
- Render uchun `health` endpoint va webhook sozlamalari tayyor

## Muhit o'zgaruvchilari

`.env.example` asosida `.env` yarating:

```env
BOT_TOKEN=your_bot_token
ADMIN_CHAT_IDS=123456789,987654321
MAIN_ADMIN_ID=123456789
WEBHOOK_BASE_URL=https://your-service.onrender.com
WEBHOOK_PATH=/webhook
WEBHOOK_SECRET=change_me
```

Izoh:
- `MAIN_ADMIN_ID` qiymati `ADMIN_CHAT_IDS` ichida bo‘lishi shart
- Render'da `WEBHOOK_BASE_URL` ni alohida kiritmasangiz ham bo‘ladi, servis odatda `RENDER_EXTERNAL_URL` orqali avtomatik aniqlanadi
- Lokal testda webhook ishlatmasangiz `WEBHOOK_BASE_URL` ni bo‘sh qoldiring, bot polling rejimida ishlaydi

## Lokal ishga tushirish

### Oddiy usul
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m main
```

### Docker
```bash
docker compose up --build
```

## Render'ga joylash

Repo ichidagi `render.yaml` loyiha uchun tayyorlangan. Deploy qilish tartibi:

1. Loyihani GitHub'ga yuklang
2. Render'da `New +` -> `Blueprint` ni tanlang
3. Repository'ni ulang
4. Quyidagi secret env'larni kiriting:
   - `BOT_TOKEN`
   - `ADMIN_CHAT_IDS`
   - `MAIN_ADMIN_ID`
5. Deploy qiling

Bot quyidagi endpointlarni ochadi:
- `GET /health` -> healthcheck
- `POST /webhook` -> Telegram webhook endpoint

## Muhim eslatma

- Agar free plan ishlatsangiz, `data/` ichidagi SQLite va Excel fayllar servis qayta deploy bo‘lganda yo‘qolishi mumkin
- Ma'lumotlarni saqlab qolish kerak bo‘lsa, Render disk yoki tashqi baza ishlatish tavsiya qilinadi
- Haqiqiy `.env` faylini repo yoki zip ichiga qo‘shmang

## Ma'lumot fayllari
- Baza: `data/bot_database.db`
- Excel: `data/murojaatlar.xlsx`
