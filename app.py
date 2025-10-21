from flask import Flask
import threading

app = Flask(__name__)
visitor_count = 0
lock = threading.Lock()

@app.route('/')
def index():
    global visitor_count
    with lock:
        visitor_count += 1
        count = visitor_count
    return f'Visitor count: {count}'

if __name__ == '__main__':
    app.run(debug=True)
