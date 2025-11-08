from flask import Flask, render_template, request, redirect, url_for
from queue_deque import Queue, Deque

app = Flask(__name__)

queue = Queue()
deque = Deque()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/works', methods=['GET', 'POST'])
def works_page():
    return render_template('works.html')

@app.route('/queue', methods=['GET', 'POST'])
def queue_page():
    if request.method == 'POST':
        action = request.form.get('action')
        if action == 'enqueue':
            value = request.form.get('value')
            if value:
                queue.enqueue(value)
        elif action == 'dequeue':
            queue.dequeue()
    return render_template('queue.html', queue_display=queue.display())

@app.route('/deque', methods=['GET', 'POST'])
def deque_page():
    if request.method == 'POST':
        action = request.form.get('action')
        if action == 'push_front':
            value = request.form.get('value')
            if value:
                deque.push_front(value)
        elif action == 'push_back':
            value = request.form.get('value')
            if value:
                deque.push_back(value)
        elif action == 'pop_front':
            deque.pop_front()
        elif action == 'pop_back':
            deque.pop_back()
    return render_template('deque.html', deque_display=deque.display())

if __name__ == '__main__':
    app.run(debug=True)
