import os
import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request
from google import genai

load_dotenv()

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/summarize", methods=["POST"])
def summarize():
    data = request.get_json(silent=True) or {}
    url = (data.get("url") or "").strip()

    if not url.startswith(("http://", "https://")):
        return jsonify({"error": "Enter a valid URL starting with http:// or https://"}), 400

    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        return jsonify({"error": "GEMINI_API_KEY is missing in .env"}), 500

    try:
        res = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=10)
        res.raise_for_status()

        soup = BeautifulSoup(res.text, "html.parser")
        for tag in soup(["script", "style", "nav", "footer", "header"]):
            tag.decompose()

        text = " ".join(soup.get_text().split())[:12000]
        if not text:
            return jsonify({"error": "No readable text found on this page."}), 400

        client = genai.Client(api_key=api_key)
        interaction = client.interactions.create(
            model="gemini-3.5-flash-lite",
            input=f"Summarize this webpage in 3 to 5 clear sentences:\n\n{text}",
            store=False,
        )

        return jsonify({"summary": interaction.output_text})
    except requests.RequestException as e:
        return jsonify({"error": f"Could not fetch webpage: {e}"}), 400
    except Exception as e:
        print("Error:", e)
        return jsonify({"error": "Something went wrong while summarizing."}), 500


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    app.run(debug=True, port=port)
