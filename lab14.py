from flask import Flask, render_template
from flask_bootstrap import Bootstrap5


app = Flask(__name__)
boostrap = Bootstrap5(app)

@app.route('/')
def hello():
  return '<p>Andres N: afk</p>' '<p> Analeise: gg</p>'

@app.route('/andres')
def t_test():
   return render_template('template.html')
