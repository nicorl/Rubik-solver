import kociemba

def resolver_con_kociemba(estado_cubo):
    """
    Resuelve el cubo de Rubik usando el algoritmo de Kociemba.

    Args:
        estado_cubo (str): Un string de 54 caracteres que representa el
                           estado del cubo, en el orden U, R, F, D, L, B.

    Returns:
        str: La secuencia de movimientos para resolver el cubo.
        None: Si el estado del cubo es inválido o no se puede resolver.
    """
    try:
        solucion = kociemba.solve(estado_cubo)
        return solucion
    except ValueError as e:
        print(f"Error: {e}")
        print("El estado del cubo proporcionado es inválido.")
        return None

if __name__ == '__main__':
    # Este es el estado de un cubo resuelto
    #estado_resuelto = "UUUUUUUUURRRRRRRRRFFFFFFFFFDDDDDDDDDLLLLLLLLLBBBBBBBBB"
    #solucion_resuelto = resolver_con_kociemba(estado_resuelto)
    #print(f"Estado del cubo resuelto: {estado_resuelto}")
    #print(f"Solución: {solucion_resuelto}\n")

    # Este es un ejemplo de estado de cubo desordenado
    estado_desordenado = "FFRLUFRBLFLBLRRFBLLURUFLFBULLRULRBRBURBFLLRRRULRFBURBU"
    solucion_desordenado = resolver_con_kociemba(estado_desordenado)
    print(f"Estado del cubo desordenado: {estado_desordenado}")
    print(f"Solución: {solucion_desordenado}")