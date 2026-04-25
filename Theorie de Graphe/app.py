from flask import Flask, render_template, request, jsonify
from config_db import get_db_connection, init_db
from moteur_graphe import dijkstra, charger_reseau_complet

app = Flask(__name__)
init_db()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/donnees')
def get_donnees():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT id FROM lieux")
    noeuds = cursor.fetchall()
    cursor.execute("SELECT * FROM routes")
    edges = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify({"lieux": noeuds, "routes": edges})

@app.route('/api/calculer', methods=['POST'])
def calculer():
    data = request.json
    t, c = dijkstra(data['depart'], data['arrivee'])
    return jsonify({"temps": t, "chemin": c})

@app.route('/api/lieu', methods=['POST', 'DELETE'])
def gerer_lieu():
    conn = get_db_connection()
    cursor = conn.cursor()
    if request.method == 'POST':
        cursor.execute("INSERT IGNORE INTO lieux (id) VALUES (%s)", (request.json['id'],))
    elif request.method == 'DELETE':
        cursor.execute("DELETE FROM lieux WHERE id = %s", (request.args.get('id'),))
    conn.commit()
    return jsonify({"status": "ok"})

@app.route('/api/route', methods=['POST', 'DELETE'])
def gerer_route():
    conn = get_db_connection()
    cursor = conn.cursor()
    if request.method == 'POST':
        d, a, t = request.json['depart'], request.json['arrivee'], request.json['temps']
        cursor.execute("INSERT IGNORE INTO lieux (id) VALUES (%s)", (d,))
        cursor.execute("INSERT IGNORE INTO lieux (id) VALUES (%s)", (a,))
        cursor.execute("INSERT INTO routes (depart, arrivee, temps) VALUES (%s, %s, %s)", (d, a, t))
    elif request.method == 'DELETE':
        cursor.execute("DELETE FROM routes WHERE id = %s", (request.args.get('id'),))
    conn.commit()
    return jsonify({"status": "ok"})

if __name__ == '__main__':
    app.run(debug=True)
