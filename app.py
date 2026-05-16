from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Permite la conexión segura con el Frontend

# Peso numérico para evaluar las prioridades de los paquetes
PRIORIDADES = {
    'Alta': 3,
    'Media': 2,
    'Baja': 1
}

def quicksort_logistico(arr):
    """
    Algoritmo QuickSort personalizado para el proyecto.
    Ordena por prioridad (de mayor a menor) y por distancia (de menor a mayor).
    """
    if len(arr) <= 1:
        return arr
    
    # Elegimos el elemento central como pivote
    pivote = arr[len(arr) // 2]
    
    izq = []
    centro = []
    der = []
    
    for paquete in arr:
        peso_paquete = PRIORIDADES[paquete['prioridad']]
        peso_pivote = PRIORIDADES[pivote['prioridad']]
        
        # REGLA 1: Comparar por prioridad (las altas van a la izquierda/primero)
        if peso_paquete > peso_pivote:
            izq.append(paquete)
        elif peso_paquete < peso_pivote:
            der.append(paquete)
        else:
            # REGLA 2: Si tienen la misma prioridad, se evalúa por menor distancia
            if paquete['distancia'] < pivote['distancia']:
                izq.append(paquete)
            elif paquete['distancia'] > pivote['distancia']:
                der.append(paquete)
            else:
                centro.append(paquete)
                
    return quicksort_logistico(izq) + centro + quicksort_logistico(der)


@app.route('/optimizar', methods=['POST'])
def optimizar_ruta():
    # Recibe el JSON enviado desde la interfaz web
    datos = request.get_json()
    lista_paquetes = datos.get('paquetes', [])
    
    if not lista_paquetes:
        return jsonify({'status': 'error', 'mensaje': 'No se enviaron paquetes'}), 400
    
    # Ejecuta el algoritmo puro de ordenamiento
    ruta_optima = quicksort_logistico(lista_paquetes)
    
    # Retorna los resultados ordenados en formato JSON
    return jsonify({
        'status': 'success',
        'ruta_optima': ruta_optima
    })

if __name__ == '__main__':
    # Ejecuta el servidor local en el puerto 5000
    app.run(debug=True, port=5000)