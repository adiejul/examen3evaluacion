def test_calcular_precio_final(precio : int, descuento: int):
    '''
    funcion para que reciba un precio y descuento a aplicar y devuelve el total con el descuento aplicado

    args: 
        precioFinal (int) variable que realiza la cuenta de los parametros recibidos
        
    returns:
        int: devuelve el precio final calculado
        
    '''
    
    
    precioFinal = precio - ((precio*descuento)/100)
    
    
    return precioFinal
    
if __name__=='__main__':
    print (test_calcular_precio_final(5, 10))
