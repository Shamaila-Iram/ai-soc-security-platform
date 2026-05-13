from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/ai-analysis')
def ai_analysis():
    return jsonify({
        "engine": "ai-threat-engine",
        "prediction": "suspicious-behavior-detected",
        "confidence": "94%"
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=7003)