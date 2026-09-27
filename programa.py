#este es el programa principal
#si necesitan aiuda avisan 
def registrar_jugador(lista_ids, lista_nicks, lista_nombres):
    print("\n--- REGISTRAR NUEVO JUGADOR ---")
    
    while True:
        id_jugador = input("Ingrese el ID del jugador: ").strip()
        
        if len(id_jugador) == 0 :
            print("El ID no puede estar vacío.")
            continue
        if id_jugador.isdigit()==False:
            print("El ID solo debe tener numeros")
            continue
  
        if lista_ids.count(id_jugador) > 0:
            print("Este ID ya está registrado. Intente con otro.")
            continue
        else:
            break  

   
    while True:
        nickname = input("Ingrese el Nickname del jugador: ").strip()
        
        if len(nickname) == 0:
            print("El nickname no puede estar vacío.")
            continue
        
        
        nicks_minusculas = []
        for i in range(len(lista_nicks)):
            nicks_minusculas.append(lista_nicks[i].lower())
            
        if nicks_minusculas.count(nickname.lower()) > 0:
            print("Este Nickname ya está registrado. Intente con otro.")
        else:
            break

  
    while True:
        nombre = input("Ingrese el nombre completo del jugador: ").strip()
        espacios_no= nombre.replace(" ","")
        
        if len(nombre) == 0:
            print("El nombre no puede estar vacío.")
            continue
        if espacios_no.isalpha()==False:
            print("El nombre solo puede tener letras")
            continue
        else:
            break

    lista_ids.append(id_jugador)
    lista_nicks.append(nickname)
    lista_nombres.append(nombre)  
    
    print(f"\n¡Jugador {nickname} registrado con éxito!")
    
    


def consultar_listar_jugadores(lista_ids, lista_nicks, lista_nombres):
    print("\n--- LISTA DE JUGADORES REGISTRADOS ---")
    

    print("ID | Nickname | Nombre Completo")
    print("---------------------------------------------------------------")
    
    for i in range(len(lista_ids)):
        id = lista_ids[i]
        nick = lista_nicks[i]
        nom = lista_nombres[i]
        
        print(f"{id} | {nick} | {nom}")
    
    print("---------------------------------------------------------------")





#pramaprincipal
ids_principal = []
nicks_principal = []
nombres_principal = []
valor=0
while True:
    while True:
        print("\n====================================")
        print("      TORNEO DE VIDEOJUEGOS           ")
        print("====================================")
        print("1. Registrar jugador")
        print("2. Registrar equipo")
        print("3. Inscribir participante")
        print("4. Ver participantes inscritos")
        print("5. Registrar partida")
        print("6. Registrar resultado")
        print("7. Ver partidas")
        print("8. Ver ranking")
        print("9. Ver reportes")
        print("10. Salir")
        print("====================================")
    
        opcion = int(input("Seleccione una opción (1-3): ").strip())
        if opcion>=1 and opcion<=10:
            break
    match opcion:
        case 1:
            valor=0
            registrar_jugador(ids_principal, nicks_principal, nombres_principal)
            valor=1
        case 2:
            break
        case 3:
           break
        case 4:
            if valor==1:
                consultar_listar_jugadores(ids_principal, nicks_principal, nombres_principal)
            else:
                print(" ")
                print("PRIMERO REGISTRA EL JUGADOR")
                print(" ")       
            
        case 6:
             break     
        case 7:
            break
         
        case 8:
            break      
        case 9:
            break      
        case 10:
            print("\nSalir")
            break
        
