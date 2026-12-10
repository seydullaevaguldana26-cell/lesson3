from flask import Flask,render_template

app=Flask(__name__)
@app.route('/')
def homapage():
    datas=['Rasul','Guldana','Periza','Shahlo','Roza']
    return render_template('home.html',datas=datas)
if __name__=='__main__':
    app.run(debug=True)