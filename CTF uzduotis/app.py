from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/slaptasdalykas')
def netinkamas():
    return render_template('netinkamas.html')

@app.route('/FLAKY')
def secret():
    return render_template('slaptas.html')

if __name__ == '__main__':
    app.run(debug=True)