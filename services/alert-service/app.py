from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/alerts')
def alerts():
    return jsonify({
        "service": "alert-service",
        "soc_status": "active",
        "severity": "medium"
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=7001)