from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello():
    return "Hello, World! This is my first Flask app."

if __name__ == '__main__':
    print("Flask app is starting...")  # 👈 Add this line here
    app.run(host='0.0.0.0', port=5000)

