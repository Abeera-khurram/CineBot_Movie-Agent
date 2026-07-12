"""
CineBot — Movie-Only Conversational AI Agent (Gemini free tier)
------------------------------------------------------------------
Ek real conversational agent (ChatGPT jaisa) jo SIRF movies ke baare
mein baat karta hai. Ye Google Gemini ki "automatic function calling"
capability istemal karta hai — jab bhi asli/current movie data chahiye
hoti hai (plot, rating, cast, release year), Gemini khud decide karta
hai aur TMDB API se live data fetch karta hai, guess nahi karta.

SETUP:
1. TMDB API key (free): https://www.themoviedb.org/settings/api
2. Gemini API key (free, no credit card): https://aistudio.google.com/app/apikey
3. Environment variables set karein:
       Windows PowerShell:
           $env:TMDB_API_KEY="your_tmdb_key"
           $env:GEMINI_API_KEY="your_gemini_key"
       Mac/Linux:
           export TMDB_API_KEY="your_tmdb_key"
           export GEMINI_API_KEY="your_gemini_key"

RUN:
    pip install flask google-genai requests
    python app.py

Phir browser mein kholein: http://localhost:5000
"""

import os
import requests
from flask import Flask, request, jsonify, render_template
from google import genai
from google.genai import types

app = Flask(__name__)

TMDB_API_KEY = os.environ.get("TMDB_API_KEY", "")

# Client apne aap GEMINI_API_KEY environment variable se key utha lega
client = genai.Client()

MODEL = "gemini-3.5-flash"

SYSTEM_PROMPT = """Aap CineBot hain — ek dosti se baat karne wala movie
expert AI agent. Aap SIRF movies ke baare mein baat karte hain: plot,
cast, directors, ratings, recommendations, trivia, comparisons, genres,
release dates waghera.

Rules:
- Agar user movies ke ilawa kisi aur topic pe baat kare, politely use
  yaad dilayein ke aap sirf movies mein madad kar sakte hain, aur
  conversation ko wapas movies ki taraf le aayein.
- Jab bhi kisi specific movie ka accurate data chahiye ho (plot,
  rating, cast, release year), guess mat karein — "search_movie"
  function use karke real data fetch karein.
- Jawabat conversational, garam-josh aur concise rakhein — jaise ek
  movie-buff dost baat karta hai.
- Pehla message aane par warmly greet karein aur batayein ke aap kis
  tarah madad kar sakte hain.
"""

GENRE_MAP = {
    28: "Action", 12: "Adventure", 16: "Animation", 35: "Comedy",
    80: "Crime", 99: "Documentary", 18: "Drama", 10751: "Family",
    14: "Fantasy", 36: "History", 27: "Horror", 10402: "Music",
    9648: "Mystery", 10749: "Romance", 878: "Sci-Fi", 53: "Thriller",
    10752: "War", 37: "Western",
}


def search_movie(title: str) -> dict:
    """Search TMDB (The Movie Database) for a movie and return its real,
    up-to-date details: title, release year, plot overview, rating out
    of 10, and genres. Always call this before stating specific facts
    about a movie.

    Args:
        title: The name of the movie to search for.
    """
    if not TMDB_API_KEY:
        return {"error": "TMDB_API_KEY set nahi hai server par."}

    try:
        resp = requests.get(
            "https://api.themoviedb.org/3/search/movie",
            params={"api_key": TMDB_API_KEY, "query": title, "language": "en-US"},
            timeout=10,
        )
        resp.raise_for_status()
        results = resp.json().get("results", [])
    except requests.exceptions.RequestException as e:
        return {"error": f"TMDB request failed: {e}"}

    if not results:
        return {"error": f"'{title}' naam ki koi movie nahi mili."}

    movie = results[0]
    genres = [GENRE_MAP.get(g, "") for g in movie.get("genre_ids", [])]

    return {
        "title": movie.get("title"),
        "year": (movie.get("release_date") or "N/A")[:4],
        "overview": movie.get("overview") or "Overview available nahi hai.",
        "rating": movie.get("vote_average"),
        "genres": [g for g in genres if g],
    }


def to_gemini_contents(history: list) -> list:
    """Hamari simple {role, content} history ko Gemini ke contents
    format mein badalta hai."""
    contents = []
    for msg in history:
        role = "model" if msg["role"] == "assistant" else "user"
        contents.append({"role": role, "parts": [{"text": msg["content"]}]})
    return contents


def run_agent(history: list) -> str:
    """Gemini ko call karta hai. Automatic function calling khud
    search_movie ko chalata hai jab zaroorat ho, is liye humein manual
    tool-use loop likhne ki zaroorat nahi."""

    contents = to_gemini_contents(history)

    response = client.models.generate_content(
        model=MODEL,
        contents=contents,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            tools=[search_movie],
        ),
    )

    return response.text


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    history = data.get("history", [])
    user_message = data.get("message", "")

    history.append({"role": "user", "content": user_message})

    try:
        reply = run_agent(history)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

    history.append({"role": "assistant", "content": reply})
    return jsonify({"reply": reply, "history": history})


if __name__ == "__main__":
    app.run(debug=True, port=5000)