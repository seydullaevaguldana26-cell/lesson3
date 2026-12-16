from flask import Flask,render_template,request,redirect

import sqlite3
import os

def connect_db():
    my_db=sqlite3.connect('example.db')
    
    return my_db
conn=connect_db()
conn.execute('''
CREATE TABLE IF NOT EXISTS users( 
id INTEGER PRIMARY KEY AUTOINCREMENT,
tovar TEXT NOT NULL,
price INTEGER NOT NULL,
magliwmat TEXT NOT NULL)
''')

def add_to_db(name,price,info):
    conn=connect_db()
    conn.execute('''
    INSERT INTO users(tovar,price,magliwmat)
    VALUES(?,?,?)
    ''', (name,price,info))
    conn.commit()
    conn.close()
app=Flask(__name__)



@app.route('/')
def homapage():
    db=connect_db()
    datas=db.execute('SELECT tovar, price, magliwmat FROM users').fetchall()
    db.close()
    return render_template('home.html',datas=datas)
@app.route('/add_product',methods=['POST','GET'])
def add_pr():
    if request.method=='POST':

        tovar=request.form.get('tovar')
        price=request.form.get('price')
        info=request.form.get('magliwmat')
        print(tovar,price,info)
        add_to_db(name=tovar,price=price,info=info)
        return redirect('/')

    return render_template('add.html')

if __name__=='__main__':
    port=int(os.environ.get('PORT',5000))
    app.run(host='0.0.0.0',port=port)