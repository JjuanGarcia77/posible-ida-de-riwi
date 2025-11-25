"""
importing datetime so that the exact time can be set when it was added
"""
import datetime
"""
creation of list and dictionary whose id starts from 1
"""
product_inventory = {}
next_product_id = 1

sales_records = []
next_sale_id = 1
"""
Creating a function to search for your product by ID
"""
def find_product(product_id: int):
    return product_inventory.get(product_id)
"""
Creating a function that checks if the value is of the correct type and range and tracks its new product registration with its errors...
"""
def is_valid_input(value, data_type: type, min_value=None, max_value=None):
    try:
        if data_type is str and (not isinstance(value, str) or not value.strip()):
            return False
        
        if data_type in (int, float):
            value = data_type(value) 
            
            if min_value is not None and value < min_value:
                return False
            if max_value is not None and value > max_value:
                return False
            return True
        
        return isinstance(value, data_type)
    except ValueError:
        return False
    except Exception:
        return False
"""
to register the product in the inventory with their names
"""
def register_product(title: str, author: str, category: str, price: float, stock_quantity: int):
    global next_product_id
    
    if not all([title, author, category]):
        print(" Error: Título, autor y categoría son obligatorios.")
        return None
    if not is_valid_input(price, float, 0.01):
        print(" Error: El precio debe ser un número positivo.")
        return None
    if not is_valid_input(stock_quantity, int, 0):
        print(" Error: La cantidad en stock debe ser un número entero no negativo.")
        return None
        
    new_product = {
        'title': title.strip(),
        'author': author.strip(),
        'category': category.strip(),
        'price': round(price, 2),
        'stock_quantity': stock_quantity
    }
    
    product_inventory[next_product_id] = new_product
    product_id = next_product_id
    next_product_id += 1
    print(f" Éxito: Producto '{title}' registrado con ID: {product_id}.")
    return product_id

"""
"View and display product details."
"""
def view_product(product_id: int):
    product = find_product(product_id)
    if product:
        print("\n--- DETALLES DEL PRODUCTO ---")
        print(f"ID: {product_id}")
        print(f"Título: {product['title']}")
        print(f"Autor: {product['author']}")
        print(f"Categoría: {product['category']}")
        print(f"Precio: ${product['price']:.2f}")
        print(f"Stock: {product['stock_quantity']} unidades")
        print("-----------------------------\n")
    else:
        print(f" Aviso: No se encontró ningún producto con ID {product_id}.")

"""
update price
"""
def update_product(product_id: int, new_price: float = None, new_stock: int = None):
    
    product = find_product(product_id)
    if not product:
        print(f" Aviso: No se encontró ningún producto con ID {product_id} para actualizar.")
        return

    updated = False
    
    if new_price is not None:
        if not is_valid_input(new_price, float, 0.01):
            print(" Error: El nuevo precio debe ser un número positivo. Actualización de precio fallida.")
        else:
            product['price'] = round(new_price, 2)
            updated = True
            
    if new_stock is not None:
        if not is_valid_input(new_stock, int, 0):
            print(" Error: La nueva cantidad en stock debe ser un número entero no negativo. Actualización de stock fallida.")
        else:
            product['stock_quantity'] = new_stock
            updated = True
            
    if updated:
        print(f" Éxito: Producto ID {product_id} ('{product['title']}') actualizado.")
    else:
        print(f" Aviso: No se realizaron cambios en el producto ID {product_id}.")

"""
"Remove a product from the inventory."
"""
def delete_product(product_id: int):

    if product_id in product_inventory:
        deleted_product = product_inventory.pop(product_id)
        print(f" Éxito: Producto '{deleted_product['title']}' (ID: {product_id}) eliminado del inventario.")
    else:
        print(f" Aviso: No se encontró ningún producto con ID {product_id} para eliminar.")

def register_sale(client_name: str, product_id: int, quantity: int, discount_percent: float = 0.0):
    global next_sale_id
    
    product = find_product(product_id)
    
    if not product:
        print(f" Error de venta: Producto ID {product_id} no existe.")
        return None
        
    if not is_valid_input(quantity, int, 1):
        print(" Error de venta: La cantidad vendida debe ser un número entero positivo.")
        return None
        
    if not is_valid_input(discount_percent, float, 0, 100):
        print(" Error de venta: El descuento debe estar entre 0 y 100.")
        return None
        
    if product['stock_quantity'] < quantity:
        print(f" Error de venta: Stock insuficiente. Disponible: {product['stock_quantity']}. Solicitado: {quantity}.")
        return None
        
    product['stock_quantity'] -= quantity
    
    new_sale = {
        'sale_id': next_sale_id,
        'client_name': client_name.strip(),
        'product_id': product_id,
        'quantity': quantity,
        'sale_date': datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        'discount_percent': round(discount_percent, 2)
    }
    
    sales_records.append(new_sale)
    sale_id = next_sale_id
    next_sale_id += 1
    
    print(f" Éxito: Venta #{sale_id} registrada. Nuevo stock de '{product['title']}': {product['stock_quantity']}.")
    return sale_id

def view_sales():
    print("\n--- REGISTRO DE VENTAS ---")
    if not sales_records:
        print("No hay ventas registradas.")
        return
        
    for sale in sales_records:
        product = find_product(sale['product_id'])
        product_title = product['title'] if product else "PRODUCTO ELIMINADO"
        
        print(f"Venta #{sale['sale_id']} ({sale['sale_date']})")
        print(f"  Cliente: {sale['client_name']}")
        print(f"  Producto: {product_title} (ID: {sale['product_id']})")
        print(f"  Cantidad: {sale['quantity']}, Descuento: {sale['discount_percent']}%")
    print("--------------------------\n")

def calculate_sale_totals(product_id: int, quantity: int, discount_percent: float):
    product = find_product(product_id)
    if not product:
        return 0.0, 0.0
        
    base_price = product['price'] * quantity
    
    gross_calculator = lambda price: price
    gross_income = gross_calculator(base_price)

    discount_multiplier = (100 - discount_percent) / 100
    net_calculator = lambda price, multiplier: price * multiplier
    net_income = net_calculator(base_price, discount_multiplier)
    
    return round(net_income, 2), round(gross_income, 2)

def report_top_selling_products(top_n=3):
    product_sales_count = {} 
    
    for sale in sales_records:
        product_sales_count[sale['product_id']] = product_sales_count.get(sale['product_id'], 0) + sale['quantity']
        
    sorted_sales = sorted(product_sales_count.items(), key=lambda item: item[1], reverse=True)
    
    print(f"\n--- TOP {top_n} PRODUCTOS MÁS VENDIDOS ---")
    if not sorted_sales:
        print("No hay ventas para generar el reporte.")
        return
        
    for i, (product_id, total_sold) in enumerate(sorted_sales[:top_n]):
        product = find_product(product_id)
        title = product['title'] if product else "PRODUCTO ELIMINADO"
        print(f"{i+1}. {title} (ID: {product_id}) - {total_sold} unidades vendidas.")
        
    print("------------------------------------------\n")

def report_sales_by_author():
    author_sales_data = {} 
    
    for sale in sales_records:
        product = find_product(sale['product_id'])
        if not product:
            continue
            
        author = product['author']
        net, gross = calculate_sale_totals(sale['product_id'], sale['quantity'], sale['discount_percent'])
        
        if author not in author_sales_data:
            author_sales_data[author] = {'net_income': 0.0, 'gross_income': 0.0, 'total_items': 0}
            
        author_sales_data[author]['net_income'] += net
        author_sales_data[author]['gross_income'] += gross
        author_sales_data[author]['total_items'] += sale['quantity']
        
    print("\n--- REPORTE DE VENTAS TOTALES POR AUTOR ---")
    if not author_sales_data:
        print("No hay ventas con autores válidos para generar el reporte.")
        return
        
    for author, data in author_sales_data.items():
        print(f"\nAutor: **{author}**")
        print(f"  Unidades vendidas: {data['total_items']}")
        print(f"  Ingreso Bruto (sin descuento): ${data['gross_income']:.2f}")
        print(f"  Ingreso Neto (con descuento): ${data['net_income']:.2f}")

    print("------------------------------------------\n")

def handle_product_registration():
    "Handles data entry to register a product."
    print("\n--- REGISTRAR NUEVO PRODUCTO ---")
    title = input("Título: ")
    author = input("Autor: ")
    category = input("Categoría: ")
    
    while True:
        try:
            price = float(input("Precio (ej: 19.99): "))
            if is_valid_input(price, float, 0.01):
                break
            else:
                print(" Entrada inválida. El precio debe ser un número positivo.")
        except ValueError:
            print(" Entrada inválida. Por favor, introduzca un número.")
            
    while True:
        try:
            stock = int(input("Cantidad en Stock: "))
            if is_valid_input(stock, int, 0):
                break
            else:
                print(" Entrada inválida. El stock debe ser un número entero no negativo.")
        except ValueError:
            print(" Entrada inválida. Por favor, introduzca un número entero.")
            
    register_product(title, author, category, price, stock)


def handle_update_product():
    """Handles data entry to update a product."""
    print("\n--- ACTUALIZAR PRODUCTO ---")
    
    while True:
        try:
            product_id = int(input("ID del producto a actualizar: "))
            if find_product(product_id):
                break
            else:
                print(f" Producto con ID {product_id} no encontrado.")
        except ValueError:
            print(" Entrada inválida. El ID debe ser un número entero.")

    new_price = None
    price_input = input("Nuevo Precio (dejar vacío para no cambiar): ")
    if price_input:
        try:
            new_price = float(price_input)
        except ValueError:
            print(" Formato de precio inválido. No se actualizará el precio.")
            new_price = None

    new_stock = None
    stock_input = input("Nueva Cantidad en Stock (dejar vacío para no cambiar): ")
    if stock_input:
        try:
            new_stock = int(stock_input)
        except ValueError:
            print(" Formato de stock inválido. No se actualizará el stock.")
            new_stock = None
            
    update_product(product_id, new_price, new_stock)
    
def handle_sale_registration():
    """
    "Handles data entry to record a sale."
    """
    print("\n--- REGISTRAR VENTA ---")
    client_name = input("Nombre del cliente: ")
    
    while True:
        try:
            product_id = int(input("ID del producto vendido: "))
            if find_product(product_id):
                break
            else:
                print(f" Producto con ID {product_id} no encontrado.")
        except ValueError:
            print(" Entrada inválida. El ID debe ser un número entero.")
            
    while True:
        try:
            quantity = int(input("Cantidad vendida: "))
            if is_valid_input(quantity, int, 1):
                break
            else:
                print(" La cantidad debe ser un entero positivo.")
        except ValueError:
            print(" Entrada inválida. Por favor, introduzca un número entero.")
            
    discount = 0.0
    discount_input = input("Descuento en porcentaje (0-100, dejar vacío para 0): ")
    if discount_input:
        try:
            discount = float(discount_input)
            if not is_valid_input(discount, float, 0, 100):
                print(" Descuento inválido. Se usará 0%.")
                discount = 0.0
        except ValueError:
            print(" Formato de descuento inválido. Se usará 0%.")
            discount = 0.0
            
    register_sale(client_name, product_id, quantity, discount)

"""
"Displays the main menu."
"""
def display_main_menu():

    print("\n SISTEMA DE GESTIÓN DE INVENTARIO Y VENTAS \n")
    print("--- 1. INVENTARIO ---")
    print("   11. Registrar Producto")
    print("   12. Consultar Producto por ID")
    print("   13. Actualizar Precio/Stock")
    print("   14. Eliminar Producto")
    print("--- 2. VENTAS ---")
    print("   21. Registrar Venta")
    print("   22. Consultar Todas las Ventas")
    print("--- 3. REPORTES ---")
    print("   31. Top 3 Productos Vendidos")
    print("   32. Ventas Totales por Autor")
    print("--- 9. SALIR ---")
    print("=============================================")

def main_program_loop():
    """Bucle principal de la aplicación."""
    while True:
        display_main_menu()
        choice = input("Elige una opción (número): ").strip()
        
        if choice == '11':
            handle_product_registration()
        elif choice == '12':
            try:
                product_id = int(input("Introduce el ID del producto a consultar: "))
                view_product(product_id)
            except ValueError:
                print(" Entrada inválida. El ID debe ser un número entero.")
        elif choice == '13':
            handle_update_product()
        elif choice == '14':
            try:
                product_id = int(input("Introduce el ID del producto a eliminar: "))
                delete_product(product_id)
            except ValueError:
                print(" Entrada inválida. El ID debe ser un número entero.")
        elif choice == '21':
            handle_sale_registration()
        elif choice == '22':
            view_sales()
        elif choice == '31':
            report_top_selling_products()
        elif choice == '32':
            report_sales_by_author()
        elif choice == '9':
            print(" Saliendo del sistema. ¡Gracias!")
            break
        else:
            print(" Opción no válida. Por favor, selecciona un número del menú.")

if __name__ == "__main__":
    register_product("Cien Alos de Soledad", "Gabrel García Márquez", "Novela", 25.50, 10)
    register_product("Rayela", "Julio Cortázar", "Novela", 18.00, 5)
    register_product("Dom Quijote de la Mancha", "Miguel de Cervantes", "Clásico", 30.00, 2)
    register_product("El jucio final", "Juan david","novela", 20.00, 7)
    register_product("No se que mas libros poner", "de yo", "terror", 30.00, 2)

    main_program_loop()