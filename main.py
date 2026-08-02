import os
from flask import Flask, render_template, request, redirect
# Importing the database library
from flask_sqlalchemy import SQLAlchemy


app = Flask(__name__, instance_relative_config=True)
# Connecting SQLite to the instance folder
app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{os.path.join(app.instance_path, 'diary.db')}"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
# Creating a DB
db = SQLAlchemy(app)

#Assignment #1. Create a DB table

class Card(db.Model):
    # Creación de campos
    # id
    id = db.Column(db.Integer, primary_key=True)
    # User
    user = db.Column(db.String(100), nullable=False)
    # Password
    password = db.Column(db.String(100), nullable=False)
    # Nickname
    nickname = db.Column(db.String(100), nullable=False)

    # Salida del objeto y su id
    def __repr__(self):
        return f'<Card {self.id}>'









# Running the page with content
@app.route('/')
def index():
    # Displaying the DB objects
    # Assignment #2. Display the objects from the DB in index.html
    

    cards = Card.query.order_by(Card.id).all()

    return render_template('index.html', cards=cards)

# Running the page with the card
@app.route('/card/<int:id>')
def card(id):
    # Assignment #2. Display the right card by its id
    card = Card.query.get(id)

    return render_template('card.html', card=card)

# Running the page and creating the card
@app.route('/create')
def create():
    return render_template('create_card.html')

# The card form
@app.route('/form_create', methods=['GET','POST'])
def form_create():
    if request.method == 'POST':
        user=  request.form['user']
        password =  request.form['password']
        nickname =  request.form['nickname']

        # Assignment #2. Create a way to store data in the DB
        card = Card(user=user, password=password, nickname=nickname)

        db.session.add(card)
        db.session.commit()




        return redirect('/')
    else:
        return render_template('create_card.html')


def init_db():
    os.makedirs(app.instance_path, exist_ok=True)
    with app.app_context():
        db.drop_all()
        db.create_all()


if __name__ == "__main__":
    init_db()
    app.run(debug=True)