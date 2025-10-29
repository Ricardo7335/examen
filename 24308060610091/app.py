from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        peso = float(request.form['peso'])
        altura = float(request.form['altura'])
        edad = int(request.form['edad'])
        genero = request.form['genero']

        if genero == 'masculino':
            gasto = (10 * peso) + (6.25 * altura) - (5 * edad)+5
        else:
            gasto = 10 + (9.2 * peso) + (6.25 * altura) - (5 * edad)-161

        return render_template('resultado.html', gasto=gasto)

    return render_template('formulario.html')

if __name__ == '__main__':
    app.run(debug=True)