from flask import Flask, render_template, request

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
    if request.method == "POST":
        movieSearchQuery = request.form.get("title")
        return render_template('SearchResults.html')

@app.route('/login', methods=["GET","POST"])
def login():
    if request.method == "POST":
        loginEmail = request.form.get("loginEmail")
        loginPassword = request.form.get("loginPassword")
        return f"Login Info {loginEmail} {loginPassword}"

@app.route('/signUp', methods=["GET","POST"])
def signUp():
    if request.method == "POST":
        signUpUsername = request.form.get("signUpUsername")
        signUpEmail = request.form.get("signUpEmail")
        signUpPassword = request.form.get("signUpPassword")
        signUpPassword2 = request.form.get("signUpPassword2")
        return f"Sign Up Info {signUpUsername} {signUpEmail} {signUpPassword} {signUpPassword2}"

if __name__ == '__main__':
    app.run(debug=True)