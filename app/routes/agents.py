from flask import Blueprint, render_template, redirect, url_for, request, flash
from app.models.agent import Agent
from app import db

agents_bp = Blueprint('agents', __name__)


# Список агентов
@agents_bp.route('/')
def list_agents():
    search_query = request.args.get('q')
    access_filter = request.args.get('access_level')
    query = Agent.query
    if search_query:
        query = query.filter(Agent.codename.ilike(f'%{search_query}%'))
    if access_filter and access_filter != 'Все':
        query = query.filter_by(access_level=access_filter)
    agents = query.all()
    return render_template('agents.html', agents=agents, search_query=search_query, access_filter=access_filter)


# Добавить нового агента
@agents_bp.route('/add', methods=['GET', 'POST'])
def add_agent():
    if request.method == 'POST':
        codename = request.form['codename']
        phone = request.form['phone']
        email = request.form['email']
        access_level = request.form['access_level']

        if Agent.query.filter_by(codename=codename).first():
            flash('Агент с таким кодовым именем уже существует!', 'warning')
            return redirect(url_for('agents.add_agent'))

        new_agent = Agent(
            codename=codename,
            phone=phone,
            email=email,
            access_level=access_level
        )
        db.session.add(new_agent)
        db.session.commit()
        flash('Агент успешно добавлен!', 'success')
        return redirect(url_for('agents.list_agents'))

    return render_template('add_agent.html')


# Просмотр досье агента
@agents_bp.route('/agent/<int:id>')
def view_agent(id):
    agent = Agent.query.get_or_404(id)
    return render_template('view_agent.html', agent=agent)


# Редактирование данных агента
@agents_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_agent(id):
    agent = Agent.query.get_or_404(id)
    if request.method == "POST":
        agent.codename = request.form['codename']
        agent.phone = request.form['phone']
        agent.email = request.form['email']
        agent.access_level = request.form['access_level']

        db.session.commit()
        flash('Данные агента обновлены!', 'success')
        return redirect(url_for('agents.view_agent', id=agent.id))

    return render_template('edit_agent.html', agent=agent)


# Удаление агента
@agents_bp.route('/delete/<int:id>', methods=['POST'])
def delete_agent(id):
    agent = Agent.query.get_or_404(id)
    db.session.delete(agent)
    db.session.commit()
    flash('Агент удален из базы!', 'success')
    return redirect(url_for('agents.list_agents'))


@agents_bp.route('/send_message/<int:agent_id>')
def send_message(agent_id):
    agent = Agent.query.get_or_404(agent_id)
    flash(f'Срочное сообщение агенту {agent.codename} отправлено на {agent.email}!', 'info')
    return redirect(url_for('agents.view_agent', id=agent.id))