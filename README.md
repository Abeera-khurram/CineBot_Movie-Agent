# CineBot — Movie-Only AI Agent

Ek real conversational agent (ChatGPT jaisa) jo sirf movies ke baare
mein baat karta hai. Jab bhi accurate movie data chahiye hoti hai
(plot, rating, cast, year), agent khud TMDB API se live internet data
fetch karta hai — guess nahi karta.

## Setup (ek dafa)

### 1. TMDB API key lein (free)
- https://www.themoviedb.org pe account banayein
- Settings → API → "Request an API Key" → developer option choose karein
- Apni API Key copy kar lein

### 2. Gemini API key lein (100% free, credit card nahi chahiye)
- https://aistudio.google.com/app/apikey pe jaayein
- Google account se sign in karein
- "Create API Key" pe click karein aur copy kar lein

### 3. Dependencies install karein
```bash
pip install -r requirements.txt
```

### 4. Environment variables set karein

**Windows PowerShell:**
```powershell
$env:TMDB_API_KEY="dc0ab6701bb12bde1189a354471364a9"
$env:GEMINI_API_KEY="AQ.Ab8RN6JzDRIC0K-dEEkuXbL0xbt7E1rrgNQbQun4_TVGKkibeA"
```

**Mac/Linux:**
```bash
export TMDB_API_KEY="apki_tmdb_key_yahan"
export GEMINI_API_KEY="apki_gemini_key_yahan"
```

## Chalayein

```bash
python app.py
```

Phir browser mein kholein: **http://localhost:5000**

## Kaam kaise karta hai

1. Aap chat box mein koi bhi movie-related sawal type karte hain
2. Claude decide karta hai ke real data chahiye ya nahi
3. Agar chahiye, to `search_movie` tool chalta hai jo TMDB se live
   data (title, year, plot, rating, genres) fetch karta hai
4. Claude us data ko conversational, dosti wale andaaz mein jawab
   mein pesh karta hai
5. Agar aap movies ke ilawa kisi aur topic pe baat karein, agent
   politely wapas movies ki taraf le aayega

## Files
- `app.py` — Flask backend + agent logic + TMDB integration
- `templates/index.html` — Chat UI (cinema/marquee theme)
- `requirements.txt` — Python dependencies
