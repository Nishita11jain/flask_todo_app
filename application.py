from flask import Flask, render_template, request, redirect, url_for

application = Flask(__name__)
app = application

# In-memory task list
tasks = []

@app.route('/')
def home():
    filter_by = request.args.get('filter', 'all')
    if filter_by == 'completed':
        filtered_tasks = [t for t in tasks if t['done']]
    elif filter_by == 'pending':
        filtered_tasks = [t for t in tasks if not t['done']]
    else:
        filtered_tasks = tasks
    return render_template('index.html', tasks=filtered_tasks, filter_by=filter_by, total=len(tasks))

@app.route('/add', methods=['POST'])
def add_task():
    task = request.form.get('task')
    due_date = request.form.get('due_date')
    priority = request.form.get('priority')
    if task:
        tasks.append({'task': task, 'done': False, 'due_date': due_date, 'priority': priority})
    return redirect(url_for('home'))

@app.route('/complete/<int:task_id>')
def complete_task(task_id):
    if 0 <= task_id < len(tasks):
        tasks[task_id]['done'] = True
    return redirect(url_for('home'))

@app.route('/delete/<int:task_id>')
def delete_task(task_id):
    if 0 <= task_id < len(tasks):
        tasks.pop(task_id)
    return redirect(url_for('home'))

@app.route('/about')
def about():
    return render_template('about.html')

if __name__ == "__main__":
    app.run(debug=True)
