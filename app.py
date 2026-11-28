
import os
from flask import Flask, render_template, request
from dotenv import load_dotenv
from google import genai

load_dotenv()

app = Flask(__name__)

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

@app.route("/", methods=["GET", "POST"])
def home():

    reply = ""
    error=""

    if request.method == "POST":

        message = request.form.get("message").strip()

        if not message:
            error="Please enter a question."

        elif client is None:
            error="API key is missing."    

        else:    
            try:
                response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=f"""
                Answer the following question: {message}

                Formatting instructions:
                - Use simple, plain text.
                - Do not use Markdown symbols such as ###, **, or ---.
                - Use short headings where necessary.
                - Use numbered lists for steps.
                - Keep paragraphs short and easy to read.
                - Avoid unnecessarily long answers.
                """)

                reply = response.text or "No response was generated."
            except Exception as e:
                print("error:",e)
                error="Something went wrong. Please try again."  

    return render_template("index.html", reply=reply, error=error)


if __name__ == "__main__":
    app.run(debug=True)
