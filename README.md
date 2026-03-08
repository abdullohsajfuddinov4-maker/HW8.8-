# FastAPI CRUD + JWT Auth (Postman uchun)

## 1) Ishga tushirish

### Talablar
- Python 3.10+
- PostgreSQL ishlayotgan bo'lishi kerak

### O'rnatish
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### `.env` fayl
```env
DATABASE_URL=postgresql+asyncpg://postgres:password@localhost:5432/book_crud
SECRET_KEY=istalgan-kuchli-maxfiy-kalit
```

### Serverni ishga tushirish
```bash
uvicorn main:app --reload
```

Server: `http://127.0.0.1:8000`

## 2) Auth endpointlar
Base URL: `http://127.0.0.1:8000`
Header: `Content-Type: application/json`

### 1. Signup
- Method: `POST`
- URL: `/auth/signup`
- Body (raw JSON):
```json
{
  "name": "Ali Valiyev",
  "age": 20,
  "username": "ali12345",
  "email": "ali@mail.com",
  "password": "12345"
}
```

### 2. Login
- Method: `POST`
- URL: `/auth/login`
- Body (raw JSON):
```json
{
  "username_or_email": "ali12345",
  "password": "12345"
}
```
- Javobdan `access_token` ni oling.

## 3) CRUD endpointlar (token bilan)
Quyidagi barcha `/books/*` endpointlar uchun header qo'shing:

```http
Authorization: Bearer <access_token>
```

### 1. Book create
- Method: `POST`
- URL: `/books/`
- Body (raw JSON):
```json
{
  "name": "FastAPI Book",
  "description": "Boshlang'ich kitob",
  "price": 120000
}
```

### 2. Book list
- Method: `GET`
- URL: `/books/`

### 3. Book by id
- Method: `GET`
- URL: `/books/1`

### 4. Book update
- Method: `PUT`
- URL: `/books/1`
- Body (raw JSON):
```json
{
  "name": "FastAPI Book 2",
  "description": "Yangilangan",
  "price": 150000
}
```

### 5. Book delete
- Method: `DELETE`
- URL: `/books/1`

## 4) Tez-tez uchraydigan xatolar

### `RuntimeError: avval database ulab oling`
- `.env` ichida `DATABASE_URL` to'g'ri yozilganini tekshiring
- Postgres ishga tushgan bo'lishi kerak

### `Token yaroqsiz yoki muddati tugagan`
- `Authorization` header to'g'ri ekanini tekshiring: `Bearer <token>`
- `login` qilib yangi token olib qayta urinib ko'ring

### `Login yoki parol noto'g'ri`
- `username_or_email` va `password` ni qayta tekshiring
