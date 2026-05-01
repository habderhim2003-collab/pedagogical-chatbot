from flask import Flask, render_template, request, jsonify
from flask_cors import CORS # زدنا هادي باش يتحل القفل
import google.generativeai as genai

app = Flask(__name__)
CORS(app) # تفعيل الإذن للمتصفح

# الإعدادات ديال الساروت والموديل اللي خدم ليك قبيلة
genai.configure(api_key="AIzaSyCsFWGD2GnPaIA38AEDvzxi0_xYAn8RAGw", transport='rest')
model = genai.GenerativeModel("models/gemini-2.5-flash")
@app.route('/')
def index():
 return render_template('index.html')
@app.route("/chat", methods=["POST"])
def chat_api():
    try:
        user_message = request.json["message"]
        # استعمال generate_content أحسن في هاد الحالة
        response = model.generate_content(user_message)
        return jsonify({"reply": response.text})
    except Exception as e:
        return jsonify({"reply": f"Erreur: {str(e)}"}), 500

if __name__ == "__main__":
    app.run(debug=True, port=5000)