import random

def juego_adivinanza():
    # Generar número aleatorio entre 1 y 100
    numero_secreto = random.randint(1, 100)
    intentos_maximos = 8
    intentos_realizados = 0
    
    print("¡Bienvenido al juego de adivinanza!")
    print(f"He pensado en un número entre 1 y 100. Tienes {intentos_maximos} intentos para adivinarlo.")
    
    while intentos_realizados < intentos_maximos:
        try:
            # Mostrar intentos restantes
            intentos_restantes = intentos_maximos - intentos_realizados
            print(f"\nTe quedan {intentos_restantes} intentos.")
            
            # Pedir número al usuario
            suposicion = int(input("Introduce tu número: "))
            
            # Validar que el número esté en el rango correcto
            if suposicion < 1 or suposicion > 100:
                print("Por favor, introduce un número entre 1 y 100.")
                continue
            
            intentos_realizados += 1
            
            # Comparar con el número secreto
            if suposicion == numero_secreto:
                print(f"\n¡Felicidades! ¡Has adivinado el número {numero_secreto} en {intentos_realizados} intentos!")
                return
            elif suposicion < numero_secreto:
                print("El número que buscas es MAYOR.")
            else:
                print("El número que buscas es MENOR.")
                
        except ValueError:
            print("Por favor, introduce un número válido.")
    
    # Si se acaban los intentos
    print(f"\n¡Lo siento! Has agotado tus {intentos_maximos} intentos.")
    print(f"El número secreto era: {numero_secreto}")

# Iniciar el juego
if __name__ == "__main__":
    juego_adivinanza()