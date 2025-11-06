from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello, DevOps CI/CD Pipeline!"

if __name__ == '__main__':
    # host='0.0.0.0' means accessible from anywhere (useful later in Docker)
    app.run(host='0.0.0.0', port=5000)
