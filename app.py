from flask import Flask, render_template, request
import automata_logic as logic

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    resultado = None
    operacion = None
    
    if request.method == 'POST':
        operacion = request.form.get('operacion')
        alfabeto = request.form.get('alfabeto', '').split(',')
        n = int(request.form.get('n', 0))
        
        if operacion == 'generar':
            resultado = logic.generar_cadenas(alfabeto, n)
        elif operacion == 'kleene':
            resultado = logic.kleene_star(alfabeto, n)
            
    return render_template('index.html', resultado=resultado, op=operacion)

if __name__ == '__main__':
    app.run(debug=True)