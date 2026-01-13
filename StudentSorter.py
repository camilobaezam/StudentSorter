def agregar_estudiante(lista, estudiante):
    """
    Inserta 'estudiante' en la posición correcta para mantener orden alfabético:
    primero por apellido, luego por nombre.
    """
    if len(lista) == 0:
        lista.append(estudiante)
        return
    
    nombre_est, apellido_est = estudiante.split(' ', 1)
    
    for i in range(len(lista)):
        nombre_lista, apellido_lista = lista[i].split(' ', 1)
        
        if apellido_est < apellido_lista:
            lista.insert(i, estudiante)
            return
        elif apellido_est == apellido_lista:
            if nombre_est < nombre_lista:
                lista.insert(i, estudiante)
                return
    
    # Si es mayor que todos
    lista.append(estudiante)


def mostrar_lista(lista):
    """Muestra la lista ordenada."""
    if not lista:
        print("Lista actual (vacía)")
    else:
        print("\nLista ordenada:")
        for i, est in enumerate(lista, 1):
            print(f"{i}. {est}")


def main():
    print("=== StudentSorter - Ordenador de Estudiantes ===\n")
    
    estudiantes = []
    
    while True:
        print("\nOpciones:")
        print("1. Agregar estudiante")
        print("2. Mostrar lista ordenada")
        print("3. Salir")
        
        opcion = input("\nElige una opción: ").strip()
        
        if opcion == '1':
            nuevo = input("Nombre y apellido (ej: Juan Pérez): ").strip()
            if nuevo and ' ' in nuevo:
                agregar_estudiante(estudiantes, nuevo)
                print(f"Estudiante '{nuevo}' agregado.")
            else:
                print("Formato inválido. Debe ser 'Nombre Apellido'.")
        
        elif opcion == '2':
            mostrar_lista(estudiantes)
        
        elif opcion == '3':
            print("¡Hasta luego!")
            break
        
        else:
            print("Opción inválida. Intenta de nuevo.")


if __name__ == "__main__":
    main()
