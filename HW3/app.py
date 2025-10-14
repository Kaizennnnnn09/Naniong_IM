from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)

@app.route("/",)
def registration():
    return render_template("index.html")
   

@app.route("/output",methods = ['POST','GET'])
def output():
      if request.method=='POST':
        ln = request.form['lname']
        fn = request.form['fname']
        sex = request.form['sex']
        inst = request.form['institution']
        email = request.form['email']
     
        return render_template("output.html", ln = ln, fn = fn, sex = sex,
                                inst = inst, email = email )
if __name__ == '__main__':

    app.run(debug=True)