from flask import Flask , render_template , request ,redirect,url_for,jsonify


## create a flask application 
app = Flask(__name__)


## Flask app route for the home page
@app.route("/",methods=["GET"])
def welcome():
    return "Welcome to the Flask App!"

@app.route("/index",methods=["GET"])
def index():
    return "<h1>This is the index page!</h1>"


## variable rules in Flask routes

@app.route("/success/<int:score>")
def success(score):
    return " congratuations! The average pass score is " + str(score)

@app.route("/fail/<int:score>")
def fail(score):
    return "oops! I think you need to work harder. Your average score is " + str(score )


## 

@app.route("/form",methods=["GET","POST"])
def form():
    if request.method == "GET":
        return render_template("form.html")
    else:
        maths=float(request.form["maths"])
        physics=float(request.form["physics"])
        chemistry=float(request.form["chemistry"])
        average_marks = (maths + physics + chemistry) / 3
        res=""
        if average_marks >= 90:
            res = "success"
        else:
            res = "fail"
        return redirect(url_for(res,score=average_marks))  
    
        
        #return render_template("form.html",score=average_marks
        
        
# API creation in Flask                
@app.route("/api",methods=["POST"])        
def calculate_sum():
    data = request.get_json()
    a_val=float(dict(data)["a"])
    b_val=float(dict(data)["b"])
    return jsonify({"sum": a_val + b_val})     
if(__name__ == "__main__"):
    app.run(debug=True)