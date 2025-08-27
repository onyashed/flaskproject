from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
import datetime
import os

class DBConnect:
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///event_database.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    def __init__(self):
        try:
            os.makedirs(app.instance_path)
        except OSError:
         pass
    def setup():
        with app.app_context():
        db.create_all()
        @app.route('/', methods=['GET', 'POST'])
        
    def home():
        if(request.method == 'POST'):
            db.session.add(Event(date=datetime.datetime.now(
            ).__str__(), event=request.form['eventBox']))
            db.session.commit()
            return redirect(url_for('home'))
        return render_template('home.html', eventsList=db.session.execute(db.select(Event).order_by(Event.date)).scalars())

    return app
       
  