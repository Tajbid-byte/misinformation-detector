# Real-time Misinformation Detection System

A deploy-ready full-stack starter project for analyzing news articles and social posts for credibility, extracting claims, scoring source reliability, and visualizing spread patterns.

## Tech stack

- **Frontend:** Next.js App Router, TypeScript, Tailwind CSS
- **Backend:** FastAPI, Pydantic, HTTPX, WebSocket status updates
- **AI:** Groq API through OpenAI-compatible chat completions
- **Deployment:** Vercel for frontend, Render for backend

## Project structure

```txt
misinformation-detector/
├── frontend/          # Next.js app, deploy on Vercel
└── backend/           # FastAPI app, deploy on Render
```

## 1. Backend setup locally

```bash
cd backend
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
```

Edit `.env`:

```env
GROQ_API_KEY=your_groq_api_key_here
GROQ_MODEL=llama-3.3-70b-versatile
FRONTEND_URL=http://localhost:3000
```

Run backend:

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Open:

```txt
http://localhost:8000/docs
```

## 2. Frontend setup locally

```bash
cd frontend
npm install
cp .env.example .env.local
```

Edit `.env.local`:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_WS_URL=ws://localhost:8000
```

Run frontend:

```bash
npm run dev
```

Open:

```txt
http://localhost:3000
```

## 3. Deploy backend on Render

1. Push this repository to GitHub.
2. Go to Render → New → Web Service.
3. Select the repository.
4. Use root directory: `backend`
5. Build command:

```bash
pip install -r requirements.txt
```

6. Start command:

```bash
uvicorn app.main:app --host 0.0.0.0 --port $PORT
```

7. Add environment variables:

```env
GROQ_API_KEY=your_groq_api_key_here
GROQ_MODEL=llama-3.3-70b-versatile
FRONTEND_URL=https://your-frontend-domain.vercel.app
```

After deployment, copy your Render backend URL, for example:

```txt
https://misinformation-detector-api.onrender.com
```

## 4. Deploy frontend on Vercel

1. Import the same GitHub repository into Vercel.
2. Set root directory: `frontend`
3. Add environment variables:

```env
NEXT_PUBLIC_API_URL=https://your-render-backend-url.onrender.com
NEXT_PUBLIC_WS_URL=wss://your-render-backend-url.onrender.com
```

4. Deploy.

## API endpoints

### Health

```http
GET /health
```

### Analyze content

```http
POST /api/v1/analyze
Content-Type: application/json

{
  "content": "Paste article or social media post here...",
  "content_type": "article",
  "source_url": "https://example.com/story"
}
```

### Sources

```http
GET /api/v1/sources
```

### Dashboard stats

```http
GET /api/v1/dashboard/stats
```

### WebSocket progress

```txt
ws://localhost:8000/api/v1/ws/{analysis_id}
```

## Important note

This is a strong MVP/starter system. It uses AI-assisted claim extraction and heuristic reliability scoring. For production use, connect official fact-checking APIs, real social platform APIs, a database, queue workers, and human-review workflows. Misinformation systems should be careful, transparent, and appealable.
