from flask import Blueprint, render_template, redirect, url_for, flash, request, jsonify
from flask_login import login_user, login_required, logout_user, current_user
from . import db
from .models import User, Task

main = Blueprint('main', __name__)

# -------------------- User Routes --------------------

@main.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')

        if not username or not email or not password:
            flash('Please fill out all fields', 'danger')
            return redirect(url_for('main.register'))

        if User.query.filter_by(username=username).first():
            flash('Username already exists', 'danger')
            return redirect(url_for('main.register'))

        user = User(username=username, email=email)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        flash('User created, please log in', 'success')
        return redirect(url_for('main.login'))

    return render_template('register.html')


@main.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        user = User.query.filter_by(username=username).first()
        if user and user.check_password(password):
            login_user(user)
            return redirect(url_for('main.tasks'))  # Redirect to tasks page
        else:
            flash('Invalid username or password', 'danger')
    return render_template('login.html')


@main.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('main.login'))

# -------------------- Home Page --------------------

@main.route('/')
def index():
    return render_template('index.html')


# -------------------- Task Routes --------------------

@main.route('/tasks')
@login_required
def tasks():
    tasks = Task.query.filter_by(user_id=current_user.id, archived=False).order_by(Task.order).all()
    memory_tasks = Task.query.filter_by(user_id=current_user.id, archived=True).order_by(Task.order).all()

    all_statuses = ['To Do', 'In Progress', 'Done']
    task_by_status = {status: [] for status in all_statuses}

    for task in tasks:
        if task.status in task_by_status:
            task_by_status[task.status].append(task)

    return render_template(
        'tasks.html',
        all_statuses=all_statuses,
        task_by_status=task_by_status,
        memory_tasks=memory_tasks
    )


@main.route('/add', methods=['POST'])
@login_required
def add_task():
    title = request.form.get('title')
    status = request.form.get('status')
    category = request.form.get('category')

    if not title or not status:
        flash('Add task failed: missing title/status', 'danger')
        return redirect(url_for('main.tasks'))

    max_order = db.session.query(db.func.max(Task.order)) \
        .filter_by(user_id=current_user.id, status=status).scalar() or 0
    new_task = Task(title=title, user_id=current_user.id, status=status, order=max_order + 1, category=category)
    db.session.add(new_task)
    db.session.commit()
    return redirect(url_for('main.tasks'))


@main.route('/delete_task/<int:task_id>', methods=['POST'])
@login_required
def delete_task(task_id):
    task = Task.query.get_or_404(task_id)

    if task.user_id != current_user.id:
        flash('You do not have permission to archive this task.', 'danger')
        return redirect(url_for('main.tasks'))

    task.archived = True
    db.session.commit()
    return redirect(url_for('main.tasks'))


@main.route('/update_status/<int:task_id>', methods=['POST'])
@login_required
def update_status(task_id):
    task = Task.query.get_or_404(task_id)

    if task.user_id != current_user.id:
        return jsonify({'error': 'Permission denied'}), 403

    new_status = request.json.get('status')
    if new_status:
        task.status = new_status
        db.session.commit()
        return jsonify({'success': True})
    return jsonify({'error': 'Missing status'}), 400


@main.route('/update_task_order', methods=['POST'])
@login_required
def update_task_order():
    data = request.get_json()
    ordered_ids = data.get('ordered_ids', [])
    for index, task_id in enumerate(ordered_ids):
        task = Task.query.get(task_id)
        if task and task.user_id == current_user.id:
            task.order = index
    db.session.commit()
    return '', 204


@main.route('/delete_forever/<int:task_id>', methods=['POST'])
@login_required
def delete_forever(task_id):
    task = Task.query.get_or_404(task_id)

    if task.user_id != current_user.id:
        flash('You do not have permission to permanently delete this task.', 'danger')
        return redirect(url_for('main.tasks'))

    db.session.delete(task)
    db.session.commit()
    return redirect(url_for('main.tasks'))
