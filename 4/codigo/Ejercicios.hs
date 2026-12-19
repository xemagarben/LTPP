{-
    Ejercicio 1:
    caso especial: dividir por 0
    Caso base: si a < b devuelve a que es el resto.
    Caso recursivo: resta b a a y vuelve a llamar a la función.
-}
resto a b
    | b == 0 = error "division por cero"
    | a < b = a
    | otherwise = resto (a - b) b

{-
    Ejercicio 2:
    Caso base: si a > b, devuelve 0
    Caso recursivo: suma a al resultado de llamar a sumatorio incrementando a en una unidad.
-}
sumatorio a b
    | a > b = 0
    | otherwise = a + sumatorio (a+1) b


{-
    Ejercicio 3:
    Caso base: si la lista está vacía, devuelve una lista vacía.
    Caso recursivo: invierte la cola xs y añade el primer elemento x al final mediante el operador de concatenación ++
    a == el primer elemento
    ar == resto de a
-}
reverso [] = []
reverso (a:ar) = reverso ar ++ [a]

{-
    Ejercicio 4:
    reutilizacion de la funcion resto para que si es != devuelva false
-}
divisible a b = resto a b == 0

{-
    Ejercicio 5:
    Comprehension list para dar a x el valor de cada elemento de [2..a-1] y aplicando la funcion divisible para retornarlo
-}
divisores a = [x | x <- [2..a-1], divisible a x]
    
{-
    Ejercicio 6:
    Comprehension list para dar a x el valor de cada valor desde 2 a la raiz y aplicando la funcion divisible para retornarlo
    caso especial: Nº menor a 2
    Caso base: si es igual a 2 retorna 2
    Casos recursivos: si no hay divisores se añade a
                      si hay divisores buscamos en el numero anterior 
-}
divisoresRaiz a = [x | x <- [2..(sqrt a)], divisible a x]
primos a
    | a < 2 = []
    | a == 2 = [2]
    | length (divisoresRaiz a) == 0 = primos (a-1) ++ [floor a]
    | otherwise = primos (a-1)

{-
    Ejercicio 7:
    caso especial: Nº menor a 0 mandar error
    Caso base: si es menor a 2 retorna a
    Casos recursivos: se llama a la funcion con el resultado de la division y se añade el resto 1/0 de MSb a LSb
-}
decBin a
    | a < 0 = error "no se pueden utilizar numeros negativos"
    | a < 2 = [a]
    | otherwise = decBin (div a 2) ++ [resto a 2]

{-
    Ejercicio 8:
    caso especial: numero /= a 0/1
    Caso base: si la lista esta vacia
    Casos recursivos: se llama a la funcion el resto de la lista y se suma el valor de la posicion de MSb a LSb
-}
binDec [] = 0
binDec (a:as)
    | a == 1 = binDec as + 2^(length(a:as) -1)
    | a == 0 = binDec as + 0
    | otherwise = error "valor no valido"

{-
    Ejercicio 9:
    Caso base: si la lista esta vacia
    Casos recursivos: se llama a la funcion y se añade a en funcidon de si a esta en el resto de la lista
-}
sinRep [] = []
sinRep (a:ar)
    | elem a ar = sinRep ar
    | otherwise = a : sinRep ar