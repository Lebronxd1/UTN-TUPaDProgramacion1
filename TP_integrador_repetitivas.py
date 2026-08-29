#Ejericicio 1 
while True:
    nombre = input("Cliente: ")
    if nombre.isalpha():
        break
    print("Error: El nombre no puede estar vacío y debe contener solo letras.")


while True:
    cantidad_str = input("Cantidad de productos: ")
    if cantidad_str.isdigit() and int(cantidad_str) > 0:
        cantidad = int(cantidad_str)
        break
    print("Error: Ingrese un número entero positivo mayor a cero.")


total_sin_descuentos = 0
total_con_descuentos = 0.0


for i in range(1, cantidad + 1):
    while True:
        precio_str = input(f"Producto {i} - Precio: ")
        if precio_str.isdigit():
            precio = int(precio_str)
            break
        print("Error: El precio debe ser un número entero.")
        
    while True:
        descuento = input("Descuento (S/N): ").strip().lower()
        if descuento == 's' or descuento == 'n':
            break
        print("Error: Debe ingresar 'S' para sí o 'N' para no.")
        

    total_sin_descuentos += precio

    if descuento == 's':
        total_con_descuentos += precio * 0.90
    else:
        total_con_descuentos += precio


ahorro_total = total_sin_descuentos - total_con_descuentos
promedio = total_con_descuentos / cantidad

print("\n--- Resumen de la compra ---")
print(f"Total sin descuentos: ${total_sin_descuentos}")
print(f"Total con descuentos: ${total_con_descuentos:.2f}")
print(f"Ahorro: ${ahorro_total:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")


#Ejercicio 2 
usuario_correcto = "alumno"
clave_correcta = "python123"
intentos = 0
acceso_concedido = False

while intentos < 3:
    intentos += 1
    print(f"Intento {intentos}/3 - ", end="")
    usuario = input("Usuario: ")
    clave = input("Clave: ")
    
    if usuario == usuario_correcto and clave == clave_correcta:
        print("Acceso concedido.")
        acceso_concedido = True
        break 
    else:
        print("Error: credenciales inválidas.")


if not acceso_concedido:
    print("Cuenta bloqueada.")
else:
    
    while True:
        print("\n1) Estado 2) Cambiar clave 3) Mensaje 4) Salir")
        opcion_str = input("Opción: ")
        
        if not opcion_str.isdigit():
            print("Error: ingrese un número válido.")
            continue
            
        opcion = int(opcion_str)
        
        if opcion < 1 or opcion > 4:
            print("Error: opción fuera de rango.")
            continue
            
        if opcion == 1:
            print("Estado: Inscripto")
            
        elif opcion == 2:
            nueva_clave = input("Nueva clave: ")
            if len(nueva_clave) < 6:
                print("Error: mínimo 6 caracteres.")
            else:
                confirmacion = input("Confirmar nueva clave: ")
                if nueva_clave == confirmacion:
                    clave_correcta = nueva_clave
                    print("Clave cambiada con éxito.")
                else:
                    print("Error: las claves no coinciden.")
                    
        elif opcion == 3:
            print("Mensaje: ¡Seguí practicando, cada línea de código te hace mejor!")
            
        elif opcion == 4:
            print("Saliendo...")
            break 







#Ejercicio 3 
lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""

while True:
    operador = input("Nombre del operador: ")
    if operador.isalpha():
        break
    print("Error: El nombre debe contener solo letras y no estar vacío.")

while True:
    print(f"\n--- Agenda (Operador: {operador}) ---")
    print("1. Reservar turno")
    print("2. Cancelar turno")
    print("3. Ver agenda del día")
    print("4. Ver resumen general")
    print("5. Cerrar sistema")
    
    opcion_str = input("Opción: ")
    if not opcion_str.isdigit():
        print("Error: Ingrese un número válido.")
        continue
        
    opcion = int(opcion_str)
    
    if opcion < 1 or opcion > 5:
        print("Error: Opción fuera de rango (1-5).")
        continue

    if opcion == 5:
        print("Cerrando el sistema. ¡Hasta luego!")
        break

    if opcion == 1 or opcion == 2 or opcion == 3:
        while True:
            dia = input("Elegir día (1=Lunes, 2=Martes): ")
            if dia == "1" or dia == "2":
                break
            print("Error: Ingrese 1 para Lunes o 2 para Martes.")
            
    if opcion == 1:
        while True:
            paciente = input("Nombre del paciente a reservar: ")
            if paciente.isalpha():
                break
            print("Error: El nombre debe contener solo letras.")
            
        if dia == "1": 
            if paciente == lunes1 or paciente == lunes2 or paciente == lunes3 or paciente == lunes4:
                print("Error: El paciente ya tiene un turno el Lunes.")
            elif lunes1 == "":
                lunes1 = paciente; print("Asignado: Lunes - Turno 1")
            elif lunes2 == "":
                lunes2 = paciente; print("Asignado: Lunes - Turno 2")
            elif lunes3 == "":
                lunes3 = paciente; print("Asignado: Lunes - Turno 3")
            elif lunes4 == "":
                lunes4 = paciente; print("Asignado: Lunes - Turno 4")
            else:
                print("Error: No hay cupos disponibles el Lunes.")
                
        elif dia == "2": 
            if paciente == martes1 or paciente == martes2 or paciente == martes3:
                print("Error: El paciente ya tiene un turno el Martes.")
            elif martes1 == "":
                martes1 = paciente; print("Asignado: Martes - Turno 1")
            elif martes2 == "":
                martes2 = paciente; print("Asignado: Martes - Turno 2")
            elif martes3 == "":
                martes3 = paciente; print("Asignado: Martes - Turno 3")
            else:
                print("Error: No hay cupos disponibles el Martes.")

    elif opcion == 2:
        while True:
            paciente = input("Nombre del paciente a cancelar: ")
            if paciente.isalpha():
                break
            print("Error: El nombre debe contener solo letras.")
            
        cancelado = False
        
        if dia == "1":
            if paciente == lunes1: lunes1 = ""; cancelado = True
            elif paciente == lunes2: lunes2 = ""; cancelado = True
            elif paciente == lunes3: lunes3 = ""; cancelado = True
            elif paciente == lunes4: lunes4 = ""; cancelado = True
            
        elif dia == "2":
            if paciente == martes1: martes1 = ""; cancelado = True
            elif paciente == martes2: martes2 = ""; cancelado = True
            elif paciente == martes3: martes3 = ""; cancelado = True
            
        if cancelado:
            print("Turno cancelado con exito.")
        else:
            print("Error: No se encontro un turno con ese nombre.")

    elif opcion == 3:
        if dia == "1":
            print("\n--- Agenda Lunes ---")
            print(f"Turno 1: {lunes1 if lunes1 != '' else '(libre)'}")
            print(f"Turno 2: {lunes2 if lunes2 != '' else '(libre)'}")
            print(f"Turno 3: {lunes3 if lunes3 != '' else '(libre)'}")
            print(f"Turno 4: {lunes4 if lunes4 != '' else '(libre)'}")
        elif dia == "2":
            print("\n--- Agenda Martes ---")
            print(f"Turno 1: {martes1 if martes1 != '' else '(libre)'}")
            print(f"Turno 2: {martes2 if martes2 != '' else '(libre)'}")
            print(f"Turno 3: {martes3 if martes3 != '' else '(libre)'}")

    elif opcion == 4:
        ocupados_lunes = 0
        if lunes1 != "": ocupados_lunes += 1
        if lunes2 != "": ocupados_lunes += 1
        if lunes3 != "": ocupados_lunes += 1
        if lunes4 != "": ocupados_lunes += 1
        libres_lunes = 4 - ocupados_lunes
        
        ocupados_martes = 0
        if martes1 != "": ocupados_martes += 1
        if martes2 != "": ocupados_martes += 1
        if martes3 != "": ocupados_martes += 1
        libres_martes = 3 - ocupados_martes
        
        print("\n--- Resumen General ---")
        print(f"Lunes: {ocupados_lunes} ocupados, {libres_lunes} libres.")
        print(f"Martes: {ocupados_martes} ocupados, {libres_martes} libres.")
        
        if ocupados_lunes > ocupados_martes:
            print("Día con más turnos: Lunes")
        elif ocupados_martes > ocupados_lunes:
            print("Día con más turnos: Martes")
        else:
            print("Ambos días tienen la misma cantidad de turnos ocupados.")



#Ejercicio 4

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""

racha_forzar = 0

while True:
    agente = input("Nombre del agente: ")
    if agente.isalpha():
        break
    print("Error: El nombre debe contener solo letras.")

print(f"\n¡Misión iniciada, agente {agente}! Tenes que abrir 3 cerraduras.")

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:
    
    if alarma == True and tiempo <= 3:
        break

    print("\n" + "-" * 40)
    print(f"Energía: {energia} | Tiempo: {tiempo} | Cerraduras: {cerraduras_abiertas}/3")
    print(f"Alarma: {'ACTIVADA' if alarma else 'Apagada'} | Código: '{codigo_parcial}'")
    print("1. Forzar cerradura")
    print("2. Hackear panel")
    print("3. Descansar")
    
    opcion_str = input("Acción (1-3): ")
    if not opcion_str.isdigit():
        print("Error: Ingrese un número válido.")
        continue
        
    opcion = int(opcion_str)
    if opcion < 1 or opcion > 3:
        print("Error: Opción fuera de rango.")
        continue

    if opcion == 1:
        racha_forzar += 1
        energia -= 20
        tiempo -= 2
        
        if racha_forzar == 3:
            alarma = True
            print("¡ALERTA! Forzaste la cerradura demasiadas veces. Se trabó y activaste la alarma.")
        else:
            if energia < 40:
                print("¡Cuidado! Tienes poca energía. Riesgo de activar la alarma.")
                while True:
                    eleccion_str = input("Elige un número del 1 al 3 para evitarla: ")
                    if eleccion_str.isdigit() and 1 <= int(eleccion_str) <= 3:
                        eleccion = int(eleccion_str)
                        break
                    print("Error: Debes ingresar 1, 2 o 3.")
                
                if eleccion == 3:
                    alarma = True
                    print("¡Mala suerte! Activaste la alarma.")
            
            if not alarma:
                cerraduras_abiertas += 1
                print("¡Éxito! Lograste forzar 1 cerradura.")
            else:
                print("Sistema de seguridad bloqueado por alarma. No puedes forzar.")

    elif opcion == 2:
        racha_forzar = 0  
        energia -= 10
        tiempo -= 3
        print("Iniciando hackeo...")
        
        for i in range(1, 5):
            codigo_parcial += "A"
            print(f"Paso {i}... Código parcial: {codigo_parcial}")
            
        if len(codigo_parcial) >= 8:
            if cerraduras_abiertas < 3:
                cerraduras_abiertas += 1
                print("¡Hackeo completado! Se abrió 1 cerradura automáticamente.")
            codigo_parcial = "" 

    elif opcion == 3:
        racha_forzar = 0  
        tiempo -= 1
        energia += 15
        
        if energia > 100:
            energia = 100
            
        if alarma == True:
            energia -= 10
            print("Descansaste, pero el ruido de la alarma te estresa (-10 energía extra).")
        else:
            print("Descansaste y recuperaste energía.")

print("\n" + "=" * 40)
if cerraduras_abiertas == 3:
    print(f"¡VICTORIA, agente {agente}! Lograste abrir la bóveda y escapar a tiempo.")
elif alarma == True and tiempo <= 3 and cerraduras_abiertas < 3:
    print("DERROTA: El sistema se bloqueó por la alarma y el tiempo restante.")
elif energia <= 0:
    print("DERROTA: Te quedaste sin energía y te desmayaste.")
elif tiempo <= 0:
    print("DERROTA: Se agotó el tiempo. Te descubrieron.")



#Ejercicio 5 
print("--- BIENVENIDO A LA ARENA ---")

while True:
    nombre = input("Nombre del Gladiador: ")
    if nombre.isalpha():
        break
    print("Error: Solo se permiten letras.")

vida_gladiador = 100          
vida_enemigo = 100           
pociones = 3                 
ataque_pesado_base = 15      
ataque_enemigo_base = 12     
turno_gladiador = True       

print("=== INICIO DEL COMBATE ===")

while vida_gladiador > 0 and vida_enemigo > 0:
    
    if turno_gladiador == True:
        print(f"\n{nombre} (HP: {vida_gladiador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones}")
        print("Elige acción:\n1. Ataque Pesado\n2. Ráfaga Veloz\n3. Curar")
        
        
        while True:
            opcion_str = input("Opción: ")
            if not opcion_str.isdigit():
                print("Error: Ingrese un número válido.")
                continue
                
            opcion = int(opcion_str)
            if opcion < 1 or opcion > 3:
                print("Error: Opción fuera de rango (1-3).")
                continue
            
            break 
            
        if opcion == 1:
            if vida_enemigo < 20:
                dano_final = ataque_pesado_base * 1.5 
                print("¡GOLPE CRÍTICO!")
            else:
                dano_final = float(ataque_pesado_base) 
                
            vida_enemigo -= dano_final
            print(f"¡Atacaste al enemigo por {dano_final} puntos de daño!")
            
        elif opcion == 2:
            print(">> ¡Inicias una ráfaga de golpes!")
            for i in range(3):
                vida_enemigo -= 5
                print("> Golpe conectado por 5 de daño")
                
        elif opcion == 3:
            if pociones > 0:
                vida_gladiador += 30
                pociones -= 1
                print("¡Te has curado! Has recuperado 30 puntos de vida.")
            else:
                print("¡No quedan pociones! Pierdes el turno.")
        
        
        turno_gladiador = False

    
    else:
        
        if vida_enemigo > 0:
            vida_gladiador -= ataque_enemigo_base
            print(f">> ¡El enemigo contraataca por {ataque_enemigo_base} puntos de daño!")
            
        
        turno_gladiador = True
        
        
        if vida_gladiador > 0 and vida_enemigo > 0:
            print("=== NUEVO TURNO ===")


print("\n" + "=" * 40)
if vida_gladiador > 0:
    print(f"¡VICTORIA! {nombre} ha ganado la batalla.")
else:
    print("DERROTA. Has caído en combate.")