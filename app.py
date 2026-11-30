from flask import Flask, render_template, request
from dao import movie_dao, review_dao, user_dao, watchlist_dao
from services import auth_service
from database.connection import get_connection

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/SignUp')
def SignUp():
    return render_template('SignUp.html')

@app.route('/SignIn')
def SignIn():
    return render_template('SignIn.html')

@app.route('/title', methods=["GET","POST"])
def title():
    if request.method == "POST" and \
        "title" in request.form:
        movieSearchQuery = request.form.get("title")
        return render_template('SearchResults.html')

@app.route('/login', methods=["GET","POST"])
def login():
    if request.method == "POST" and \
        "loginEmail" in request.form and \
        "loginPassword" in request.form:

        loginEmail = request.form.get("loginEmail")
        loginPassword = request.form.get("loginPassword")

        msg = auth_service.login_user(loginEmail, loginPassword)

        return f"Login Info {loginEmail} {loginPassword} {msg}"

@app.route('/signUp', methods=["GET","POST"])
def signUp():
    
    if request.method == "POST" and \
        "signUpUsername" in request.form and \
        "signUpEmail" in request.form and \
        "signUpPassword" in request.form and \
        "signUpPassword2" in request.form:

        signUpUsername = request.form.get("signUpUsername")
        signUpEmail = request.form.get("signUpEmail")
        signUpPassword = request.form.get("signUpPassword")
        signUpPassword2 = request.form.get("signUpPassword2")

        user_id, msg = auth_service.register_user(signUpUsername, signUpEmail, signUpPassword, signUpPassword2)

        return render_template(
        'index.html',
        msg=msg )

if __name__ == '__main__':
    app.run(debug=True)