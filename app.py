from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return "<h1>Welcome to My Python Web Project 🚀</h1><p>This is a sample Flask web app.</p>"

if __name__ == '__main__':
    app.run(debug=True)

