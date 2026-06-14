from flask import Flask,render_template #render_template will be responsible for redirecting to that particular html page
'''
It creates an instance of the flask class,
which will be your WSGI (Web server gateway interface) application.
'''

###WSGI Application
app=Flask(__name__)

@app.route("/")
def welcome():
    return "<html><H1>Welcome to this flask course</H1></html>"

@app.route("/index")
def index():
    return render_template('index.html')

@app.route("/about") #by default, all the routes are GET
def about():
    return render_template("about.html")

if __name__=="__main__":
    app.run(debug=True,port=5001) #we are giving the entry point of our application

#forms are used to take inputs from user