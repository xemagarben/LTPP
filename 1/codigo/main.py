import random

print("Hola campeón. Vamos a jugar.")

numbers = []
i = 0
while i < 5:
    numbers = numbers + [random.randint(1,10)]
    i = i + 1

print("Déjame que piense ... hummm ... ya he elegido la lista de números")

max_attemps = int(input("¿Cuántos intentos quieres tener? "))

result_arr = [0,0,0,0,0]
attemps = 0

while True:
    response = input('Adivínala: ')

    if response == 'respuestas':
        print("Mi respuesta es: --- La solución es ", numbers)
    elif response == 'exit':
        break
    else:
        attemps += 1
        if attemps >= max_attemps:
            print("Has agotado tus intentos. ¡Ha ganado la IA!")
            print("La solución era:", numbers)
            break

        numbers_response=[]
        number_str = ""

        char_pos=0
        i=0
        while char_pos < len(response):
            char = response[char_pos]

            if char.isdigit():
                number_str += char
            elif number_str != "":
                numbers_response += [int(number_str)]
                number_str = ""

            char_pos += 1

        if numbers_response == numbers:
            print("Muy bien!!! Ganaste!!! Has usado" , attemps ," intentos.")
            break

        i = 0
        while i < 5:
            result = 0
            if numbers_response[i] == numbers[i]:
                result = 1
            result_arr[i] = result
            i = i + 1

        print("Mi respuesta es: ", result_arr)