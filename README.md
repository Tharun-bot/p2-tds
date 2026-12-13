# TDS P2 agent
1. Get api_id/api_hash (my.telegram.org) and a Gemini key (aistudio.google.com, no billing).
2. Laptop: `pip install telethon && python login.py`
3. Push this folder to a PRIVATE GitHub repo.
4. render.com: New > Web Service > repo > Docker > Free. Add the variables from .env.example. Turn auto-deploy off.
5. uptimerobot.com: HTTP monitor on the Render URL, every 5 minutes.
6. Send /test_agent to @tdsiitmbot.

Never commit .env. Don't run the same TG_SESSION in two places.
