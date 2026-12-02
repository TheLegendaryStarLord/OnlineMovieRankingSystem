from flask import Flask, render_template, request, session, redirect, url_for
from dao import movie_dao, review_dao, user_dao, watchlist_dao
from services import auth_service
from database.connection import get_connection

app = Flask(__name__)
app.secret_key = 'secret_key'

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/SignUp')
def SignUp():
    return render_template('SignUp.html')

@app.route('/SignIn')
def SignIn():
    return render_template('SignIn.html')

@app.route('/Profile')
def Profile():
    return render_template('Profilepage.html')

@app.route('/watchlist')
def watchlist():
    return render_template('watchlist.html')

@app.route('/title', methods=["GET","POST"])
def title():
    if request.method == "POST" and \
        "title" in request.form:
        movieSearchQuery = request.form.get("title")
        searchTitle = movie_dao.search_movies(movieSearchQuery)
        return render_template('SearchResults.html', searchTitle=searchTitle)

@app.route('/reviews/<MovieID>', methods=["GET","POST"])
def reviews(MovieID):
    detailOf = movie_dao.get_movie(MovieID);
    
    return render_template('reviews.html', detailOf=detailOf)

@app.route('/login', methods=["GET","POST"])
def login():
    if request.method == "POST" and \
        "loginEmail" in request.form and \
        "loginPassword" in request.form:

        loginEmail = request.form.get("loginEmail")
        loginPassword = request.form.get("loginPassword")

        user = auth_service.login_user(loginEmail, loginPassword)
        if user is None:
            return f'login failed'

        account = user_dao.get_user_by_email(loginEmail)

        if account:
            session['loggedin'] = True
            session['UserID'] = account['UserID']
            session['Username'] = account['Username']
            session['Email'] = account['Email']
            session['ProfileIMG'] = account['ProfileIMG']

        return render_template('Profilepage.html')

@app.route('/logout')
def logout():
    session.pop('loggedin', None)
    session.pop('UserID', None)
    session.pop('Username', None)
    session.pop('Email', None)
    session.pop('ProfileIMG', None)

    return redirect(url_for('SignIn'))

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

        return f"{user_id} {msg}"

if __name__ == '__main__':
    app.run(debug=True)