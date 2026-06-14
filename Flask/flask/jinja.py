### Building url dynamically
### Variable rule
### Jinja 2 template engine

###Jinja2 template engine
'''
{{    }}-->expressions to print output in html
{%....%}conditions/for loops
{#...#}comments
'''

from flask import Flask,render_template,request,redirect,url_for #render_template will be responsible for redirecting to that particular html page
'''
It creates an instance of the flask class,
which will be your WSGI (Web server gateway interface) application.
'''

###WSGI Application
app=Flask(__name__)

@app.route("/")
def welcome():
    return "<html><H1>Welcome to this flask course</H1></html>"

@app.route("/index",methods=['GET'])
def index():
    return render_template('index.html')

@app.route("/about") #by default, all the routes are GET
def about():
    return render_template("about.html")

'''
@app.route("/submit",methods=['GET','POST'])
def submit():
    if request.method=='POST':
        name=request.form['name']
        return f'Hello {name}!'  #post request has got successful
    return render_template("form.html")
'''

##variable rule
@app.route('/success/<int:score>')
def success(score):
    #return "The score you got is "+str(score) ##-->this is called variable rule
    res=""
    if score>=50:
        res="PASS"
    else:
        res="FAIL"
    
    return render_template('result.html',results=res)


##variable rule
@app.route('/successres/<int:score>')
def successres(score):
    #return "The score you got is "+str(score) ##-->this is called variable rule
    res=""
    if score>=50:
        res="PASS"
    else:
        res="FAIL"
    exp={'score':score,"res":res}
    
    return render_template('result1.html',results=exp)


##variable rule->eg ->if condition
@app.route('/successif/<int:score>')
def successif(score):
  
    
    return render_template('result.html',result=score)



##variable rule
@app.route('/fail/<int:score>')
def fail(score):

    
    return render_template('result.html',results=score)


@app.route('/submit',methods=['POST','GET'])
def submit():
    total_score=0
    if request.method=='POST':
        science=float(request.form['science'])
        maths=float(request.form['maths'])
        c=float(request.form['c'])
        data_science=float(request.form['datascience'])

        total_score=(science+maths+c+data_science)/4
    else:
        return render_template('getresult.html')
    return redirect(url_for('successres',score=total_score)) ##responsible for building dynamic url


if __name__=="__main__":
    app.run(debug=True,port=5002) #we are giving the entry point of our application

#forms are used to take inputs from user

