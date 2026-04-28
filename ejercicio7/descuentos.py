def calcular_precio_final(precio : int, descuento: int):
    '''
    funcion para que reciba un precio y descuento a aplicar y devuelve el total con el descuento aplicado
    
    '''

    
    precioFinal = precio - ((precio*descuento)/100)
    
    
    return precioFinal

if __name__=='__main__':
    print (calcular_precio_final(5, 10))
