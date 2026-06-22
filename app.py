import os
from flask import Flask, render_template, request, jsonify
from google import genai
from google.genai import types

app = Flask(__name__)

# Your official copied Gemini API key
API_KEY="AQ.Ab8RN6ItLstgO03wrMSVL5hO18T_lX5HbOc8aEkCxSRpOV2UAw"
client = genai.Client(api_key=API_KEY)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate_schedule():
    data = request.json
    user_input = data.get('tasks', '')
    
    if not user_input:
        return jsonify({'error': 'Please provide a breakdown of your deadlines!'}), 400
        
    try:
        config = types.GenerateContentConfig(
            system_instruction=(
                "You are VibeSchedule AI, an empathetic, highly organized productivity partner. "
                "The user is a stressed engineering student with a messy list of upcoming deadlines. "
                "Analyze their schedule text, extract assignments/tests, estimate required time, "
                "and generate a step-by-step day-by-day roadmap. Break tasks down into clear milestones. "
                "At the end, offer exactly 3 short, comforting pieces of actionable workflow advice. "
                "Return everything using beautiful, clean Markdown formatting (headings, bullet points)."
            )
        )
        
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=user_input,
            config=config
        )
        
        return jsonify({'schedule': response.text})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)