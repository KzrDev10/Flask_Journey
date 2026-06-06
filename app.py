from flask import Flask,render_template,redirect,url_for,request,session,flash
from flask_sqlalchemy import SQLAlchemy


app = Flask(__name__)

app.secret_key = "BANANA_LECLERC"

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer,primary_key=True)
    username = db.Column(db.String(20),nullable=False)
    email = db.Column(db.String(30),unique=True,nullable=False)
    password = db.Column(db.String(30),nullable=False)

@app.route('/')
def home():
        return render_template('home.html')

@app.route('/homepage',methods=['GET','POST'])
def homep():
     if request.method == 'GET':
        usr_name = session.get('username','Guest')
        return render_template('homepage.html', username=(usr_name))
     else:
         return redirect(url_for('dashboard'))


@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == "GET":
        return render_template('sign_up.html')
    elif request.method == "POST":
        e_mail = request.form.get('email')
        
        passwrd = request.form.get('password')
        
        username = request.form.get('username')

        confirm = request.form.get('confirm_password')

        if passwrd != confirm:
            return "Passwords do not match!"
        
        
        new_user = User(username=username,email=e_mail,password = passwrd)
        
        db.session.add(new_user)
        db.session.commit()

        session['username'] = username

        return redirect(url_for('homep'))
    else:
        return redirect(url_for('home'))
    

@app.route('/dashboard', methods=['GET', 'POST'])
def dashboard():
    if request.method == 'POST':
         return redirect(url_for('home'))
    else:
        return render_template('dashboard.html')
    
    
@app.route('/login',methods=['GET', 'POST'])
def login():
     
     if request.method == 'GET':
          return render_template('log_in.html')
     else:
        e_mail =  request.form.get('email')
        pass_word = request.form.get("password")
        user_name = request.form.get('username')
        user = User.query.filter_by(username=user_name,email=e_mail , password = pass_word).first()
      
        if user:
            session['username'] = user.username
            return redirect(url_for('homep'))
        else:
            return "Doesnt exist"

        
if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True,port=5050)