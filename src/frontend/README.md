# Frontend

This folder owns the future React/Vite user experience: category selection, guided questions, policy graph UI, policy detail views, and chatbot interactions.

No frontend runtime has been initialized yet. Add files here only when the frontend implementation phase begins.

## Environment Variables

Frontend code must read API URLs from Vite environment variables instead of hard-coding localhost values.

Use:

```ts
import.meta.env.VITE_API_BASE_URL
```

Examples are provided in `.env.development.example` and `.env.production.example`.