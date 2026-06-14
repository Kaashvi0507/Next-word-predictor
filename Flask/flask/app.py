from flask import Flask
'''
It creates an instance of the flask class,
which will be your WSGI (Web server gateway interface) application.
'''

###WSGI Application
app=Flask(__name__)

@app.route("/")
def welcome():
    return "Welcome to this best flask course. It's an amazing course"

@app.route("/index")
def index():
    return "Welcome to the index page"

if __name__=="__main__":
    app.run(debug=True) #we are giving the entry point of our application