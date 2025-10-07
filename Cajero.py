clientes = {
    1001: ["Carlos", "Gómez", 2500.50],
    1002: ["Ana", "Martínez", 1800.00],
    1003: ["Luis", "Pérez", 3200.75],
    1004: ["María", "Rodríguez", 500.00]
}

for intento in range(3):  # máximo 3 intentos
    clave_ingresada = int(input("Ingrese la clave (4 dígitos): "))

    if clave_ingresada in clientes:   # verificamos si la clave existe en el diccionario
        nombre, apellido, saldo = clientes[clave_ingresada]
        print(f"✅ Bienvenido {nombre} {apellido}. Tu saldo es: ${saldo:.2f}\n") 

    
        opcion = input(
                "Digite el número de la transacción que desea realizar\n"
                "1. Ingresar Dinero\n"
                "2. Retirar Dinero\n"
                "3. Realizar transferencia\n"
                "4. Actualizar datos\n"
                "Opción: ")
        match opcion:
            case "1":
                consignar=float(input('💰 Ingresar Dinero a consignar: '))
                clientes[clave_ingresada][2] += consignar
                print(f"💰 Depósito exitoso. Nuevo saldo: ${clientes[clave_ingresada][2]:.2f}")
                break
            case "2":
                intento=0
                while intento < 3:
                    retiro=float(input('💰 Ingresar Dinero a retirar: '))
                    if retiro > clientes[clave_ingresada][2]:
                        intento+=1
                        print('Dinero insuficiente')
                    else:
                        clientes[clave_ingresada][2] -= retiro
                        print(f"💰 Retiro exitoso. Nuevo saldo: ${clientes[clave_ingresada][2]:.2f}")
                        break
                else:
                    # agotó los intentos
                    print("⛔ Ha superado el número de intentos permitidos.")
            case "3":
                clave_destino = int(input("Ingrese la clave del cliente destino: "))
                if clave_destino in clientes:
                    monto_tranferir = float(input("Ingrese el monto a transferir: "))
                    if monto_tranferir <= clientes[clave_ingresada][2]:
                        clientes[clave_ingresada][2] -= monto_tranferir
                        clientes[clave_destino][2] += monto_tranferir
                        print(f"💸 Transferencia exitosa a {clientes[clave_destino][0]} {clientes[clave_destino][1]}.")
                        print(f"Tu nuevo saldo es: ${clientes[clave_ingresada][2]:.2f}")
                    else:
                        print("❌ Fondos insuficientes.")
                else:
                    print("❌ Cliente destino no encontrado.")
            case "4":
                actualizar = input(
                "Digite el número de la actualización que desea realizar\n"
                "1. Nombre\n"
                "2. Apellido\n"
                "3. Clave\n"
                )
                match actualizar:
                    case "1":
                        nuevo_nombre = input("Ingrese el nuevo nombre: ")
                        clientes[clave_ingresada][0] = nuevo_nombre
                    case "2":
                        nuevo_apellido = input("Ingrese el nuevo apellido: ")
                        clientes[clave_ingresada][1] = nuevo_apellido
                    case "3":
                        nueva_clave = int(input("Ingrese una nueva clave de 4 dígitos: "))
            case _:
                print("❌ Opción inválida")
        
    else:
        restantes = 2 - intento  # porque range(3) → [0,1,2]
        print(f"Clave incorrecta. Te quedan {restantes} intento(s).")
else:
    # Este bloque 'else' se ejecuta si el for termina sin break
    print("Has agotado los 3 intentos.")
