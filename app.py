from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/calculer', methods=['POST'])
def calculer():
    data = request.get_json()
    a = float(data['nbr1'])
    b = float(data['nbr2'])
    operation = data['operation']

    if operation == 'addition':
        resultat = a + b
    elif operation == 'soustraction':
        resultat = a - b
    elif operation == 'multiplication':
        resultat = a * b
    elif operation == 'division':
        resultat = a / b if b != 0 else "Erreur: Division par zéro"
    else:
        resultat = "Opération non reconnue"

    return jsonify({"resultat": resultat})

if __name__ == '__main__':
    app.run(debug=False)