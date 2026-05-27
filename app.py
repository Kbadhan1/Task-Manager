import sqlite3
from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# Create database and table
def init_db():

    conn = sqlite3.connect('tasks.db')
    cur = conn.cursor()

    cur.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT NOT NULL,
            completed INTEGER DEFAULT 0,
            due_date TEXT,
            priority TEXT
        )
    ''')

    conn.commit()
    conn.close()

# Initialize database
init_db()

# Home page
@app.route('/', methods=['GET', 'POST'])
def home():

    conn = sqlite3.connect('tasks.db')
    cur = conn.cursor()

    # Add task
    if request.method == 'POST':

        task = request.form['task']
        due_date = request.form['due_date']
        priority = request.form['priority']

        cur.execute(
            '''
            INSERT INTO tasks
            (content, due_date, priority)
            VALUES (?, ?, ?)
            ''',
            (task, due_date, priority)
        )

        conn.commit()

        return redirect('/')

    # Get all tasks
    cur.execute('SELECT * FROM tasks')
    tasks = cur.fetchall()

    conn.close()

    return render_template(
        'index.html',
        tasks=tasks
    )

# Delete task
@app.route('/delete/<int:id>')
def delete(id):

    conn = sqlite3.connect('tasks.db')
    cur = conn.cursor()

    cur.execute(
        'DELETE FROM tasks WHERE id = ?',
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect('/')

# Complete task
@app.route('/complete/<int:id>')
def complete(id):

    conn = sqlite3.connect('tasks.db')
    cur = conn.cursor()

    cur.execute(
        'UPDATE tasks SET completed = 1 WHERE id = ?',
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect('/')

# Edit task
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):

    conn = sqlite3.connect('tasks.db')
    cur = conn.cursor()

    # Save updated task
    if request.method == 'POST':

        updated_task = request.form['task']
        updated_due = request.form['due_date']
        updated_priority = request.form['priority']

        cur.execute(
            '''
            UPDATE tasks
            SET content = ?, due_date = ?, priority = ?
            WHERE id = ?
            ''',
            (
                updated_task,
                updated_due,
                updated_priority,
                id
            )
        )

        conn.commit()
        conn.close()

        return redirect('/')

    # Get current task
    cur.execute(
        'SELECT * FROM tasks WHERE id = ?',
        (id,)
    )

    task = cur.fetchone()

    conn.close()

    return render_template(
        'edit.html',
        task=task
    )

# Run app
if __name__ == '__main__':
    app.run(debug=True)