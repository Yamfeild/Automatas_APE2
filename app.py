from flask import Flask, render_template, request
import automata_logic as logic

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    resultado = None
    info_crecimiento = None
    tipo = None
    pertenece = None

    if request.method == 'POST':
        tipo = request.form.get('operacion')
        alfabeto = request.form.get('alfabeto', '').replace(' ', '').split(',')
        
        if tipo == 'generar':
            n = int(request.form.get('n', 0))
            resultado = logic.generar_cadenas(alfabeto, n)
        elif tipo == 'union':
            l2 = request.form.get('lenguaje2', '').replace(' ', '').split(',')
            resultado = logic.union(alfabeto, l2)
        elif tipo == 'concat':
            l2 = request.form.get('lenguaje2', '').replace(' ', '').split(',')
            resultado = logic.concatenacion(alfabeto, l2)
        elif tipo == 'kleene_star':
            n = int(request.form.get('n', 0))
            resultado = logic.kleene(alfabeto, n)
        elif tipo == 'kleene_plus':
            n = int(request.form.get('n', 0))
            resultado = logic.kleene_plus(alfabeto, n)
        elif tipo == 'pertenencia':
            cadena = request.form.get('cadena', '')
            pertenece = logic.pertenece(cadena, alfabeto)
        elif tipo == 'crecimiento':
            info_crecimiento = logic.analizar_crecimiento(alfabeto)
            
    return render_template('index.html', resultado=resultado, crecimiento=info_crecimiento, tipo=tipo, pertenece=pertenece)

if __name__ == '__main__':
    app.run(debug=True)