from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/threats')
def threats():
    return jsonify({
        "service": "threat-service",
        "threat_level": "high",
        "status": "monitoring"
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=7002)