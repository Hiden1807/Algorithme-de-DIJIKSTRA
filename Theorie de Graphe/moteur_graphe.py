import heapq
from config_db import get_db_connection

def charger_reseau_complet():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT depart, arrivee, temps FROM routes")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    
    graphe = {}
    for r in rows:
        d, a, t = r['depart'], r['arrivee'], r['temps']
        if d not in graphe: graphe[d] = {}
        if a not in graphe: graphe[a] = {}
        graphe[d][a] = t
        graphe[a][d] = t # Bidirectionnel
    return graphe

def dijkstra(depart, destination):
    graphe = charger_reseau_complet()
    if depart not in graphe or destination not in graphe:
        return float('inf'), []

    distances = {noeud: float('inf') for noeud in graphe}
    distances[depart] = 0
    priorite = [(0, depart)]
    precedents = {noeud: None for noeud in graphe}

    while priorite:
        dist_actuelle, noeud_actuel = heapq.heappop(priorite)
        if noeud_actuel == destination: break
        if dist_actuelle > distances[noeud_actuel]: continue

        for voisin, poids in graphe[noeud_actuel].items():
            distance = dist_actuelle + poids
            if distance < distances[voisin]:
                distances[voisin] = distance
                precedents[voisin] = noeud_actuel
                heapq.heappush(priorite, (distance, voisin))

    chemin = []
    actuel = destination
    if distances[destination] != float('inf'):
        while actuel is not None:
            chemin.insert(0, actuel)
            actuel = precedents[actuel]
    return distances[destination], chemin
