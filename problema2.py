# ==============================================================================
# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA - Problema 2
# ==============================================================================

def calcular_precio_final(categoria, precio_base, categoria_objetivo, umbral_precio):
    """
    Calcula el precio final de un producto aplicando un 15% de descuento
    si pertenece a la categoría objetivo y supera el precio umbral.
    """
    porcentaje_descuento = 0.15
    
    # Lógica de negocio: ambas condiciones deben cumplirse simultáneamente
    if categoria.lower() == categoria_objetivo.lower() and precio_base > umbral_precio:
        descuento = precio_base * porcentaje_descuento
        precio_final = precio_base - descuento
    else:
        precio_final = precio_base
        
    return precio_final


def generar_reporte_menu(menu, categoria_objetivo, umbral_precio):
    """
    Recorre la matriz del menú e imprime el nombre, precio base y precio final
    de cada producto.
    """
    print("=" * 65)
    print(f"REPORTE DE PROMOCIONES DEL RESTAURANTE")
    print(f"Condición: Categoría '{categoria_objetivo}' y Precio > ${umbral_precio:,.0f}")
    print("=" * 65)
    print(f"{'PRODUCTO':<25} | {'PRECIO BASE':<15} | {'PRECIO FINAL':<15}")
    print("-" * 65)
    
    # Estructura repetitiva para recorrer cada fila de la matriz
    for producto in menu:
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]
        
        # Llamado a la función modular
        precio_final = calcular_precio_final(
            categoria, precio_base, categoria_objetivo, umbral_precio
        )
        
        # Salida formateada
        print(f"{nombre:<25} | ${precio_base:>13,.0f} | ${precio_final:>13,.0f}")
        
    print("=" * 65)


def main():
    # 1. Matriz con al menos 6 productos: [Nombre del producto, Categoría, Precio base]
    menu_restaurante = [
        ["Bandeja Paisa", "Platos Fuertes", 38000],
        ["Churrasco", "Platos Fuertes", 45000],
        ["Ajiaco Santafereño", "Platos Fuertes", 28000],
        ["Limonada de Coco", "Bebidas", 12000],
        ["Jugo Natural en Agua", "Bebidas", 7000],
        ["Cheesecake de Maracuyá", "Postres", 15000],
        ["Empanadas x3", "Entradas", 9000]
    ]
    
    # 2. Definición de criterios de la promoción
    categoria_promo = "Platos Fuertes"
    umbral_minimo = 30000
    
    # 3. Ejecución del proceso y muestra de resultados
    generar_reporte_menu(menu_restaurante, categoria_promo, umbral_minimo)


# Punto de entrada del programa
if __name__ == "__main__":
    main()