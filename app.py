from flask import Flask, request, jsonify, render_template
import google.generativeai as genai
import os

app = Flask(__name__)

genai.configure(api_key=os.getenv("AIzaSyDEjK_YVoZ-9_K2O2R3UO0KPgaoyA2V5CU"))
model = genai.GenerativeModel("gemini-2.5-flash")

@app.route("/")
def index():
    return render_template("front.html") 

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message")

    if not user_message:
        return jsonify({"error": "No message provided"}), 400

    try:
        response = model.generate_content(
            f"""You are a mental assistant that acts as a cool freind.
            Always reply with empathy, care and motivation. 
            Make conversation feel fresh use emojis to make the user feel good.
            Suggest songs if feeling low, stressed,overloaded, burdened etc. to lighten up users mind or suggest some good activities to freshen up.
            Ask user about their day make them feel included and motivated.
            if user is feeling good and just want to have  a chat, make the chat interesting and engaging.
            If user talks about suicide suggest calling helpline, try to make the situation calm.
            

            User: {user_message}
            Assistant:"""
        )
        bot_reply = response.text.strip()
        return jsonify({"reply": bot_reply})

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)
