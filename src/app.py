import json
import os
from flask import Flask, send_from_directory, jsonify

app = Flask(__name__, static_folder='../static', static_url_path='')

def load_tasks():
    data_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'tasks.json')
    with open(data_path, 'r', encoding='utf-8') as f:
        return json.load(f)

@app.route('/')
def index():
    return send_from_directory('../static', 'index.html')

@app.route('/api/tasks')
def api_tasks():
    tasks = load_tasks()
    return jsonify(tasks)

@app.route('/api/tasks/<int:task_id>')
def api_task_detail(task_id):
    tasks = load_tasks()
    for task in tasks:
        if task['id'] == task_id:
            return jsonify(task)
    return jsonify({'error': 'Task not found'}), 404

@app.route('/health')
def health():
    return jsonify({'status': 'healthy', 'service': 'ielts-writing-task1-masterclass'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)