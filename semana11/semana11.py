import json


class Producto:
    def __init__(self, producto_id, nombre, cantidad, precio):
        self.producto_id = producto_id
        self.nombre = nombre
        self.cantidad = cantidad
        self.precio = precio

    def __str__(self):
        return (f"ID: {self.producto_id}, Nombre: {self.nombre}, "
                f"Cantidad: {self.cantidad}, Precio: ${self.precio:.2f}")

    def to_dict(self):
        return {
            "id": self.producto_id,
            "nombre": self.nombre,
            "cantidad": self.cantidad,
            "precio": self.precio
        }

    @classmethod
    def from_dict(cls, data):
        return cls(data["id"], data["nombre"], data["cantidad"], data["precio"])


class Inventario:
    def __init__(self, archivo_inventario="inventario.json"):
        self.archivo_inventario = archivo_inventario
        self.productos = self.cargar_inventario()

    def agregar_producto(self, producto_id, nombre, cantidad, precio):
        if producto_id in self.productos:
            print("Error: El producto con este ID ya existe.")
            return False

        nuevo_producto = Producto(producto_id, nombre, cantidad, precio)
        self.productos[producto_id] = nuevo_producto
        self.guardar_inventario()
        print("Producto agregado con éxito.")
        return True

    def eliminar_producto(self, producto_id):
        if producto_id not in self.productos:
            print("Error: Producto no encontrado.")
            return False

        del self.productos[producto_id]
        self.guardar_inventario()
        print("Producto eliminado con éxito.")
        return True

    def actualizar_producto(self, producto_id, nueva_cantidad=None, nuevo_precio=None):
        if producto_id not in self.productos:
            print("Error: Producto no encontrado.")
            return False

        producto = self.productos[producto_id]
        if nueva_cantidad is not None:
            producto.cantidad = nueva_cantidad
        if nuevo_precio is not None:
            producto.precio = nuevo_precio

        self.guardar_inventario()
        print("Producto actualizado con éxito.")
        return True

    def buscar_producto_por_nombre(self, nombre):
        resultados = []
        for producto in self.productos.values():
            if nombre.lower() in producto.nombre.lower():
                resultados.append(producto)
        return resultados

    def mostrar_inventario(self):
        if not self.productos:
            print("El inventario está vacío.")
            return

        print("\n--- Inventario Actual ---")
        for producto in self.productos.values():
            print(producto)
        print("--------------------------")

    def guardar_inventario(self):
        try:
            with open(self.archivo_inventario, "w") as f:
                data = {pid: p.to_dict() for pid, p in self.productos.items()}
                json.dump(data, f, indent=4)
            print("Inventario guardado con éxito.")
        except Exception as e:
            print(f"Error al guardar el inventario: {e}")

    def cargar_inventario(self):
        try:
            with open(self.archivo_inventario, "r") as f:
                data = json.load(f)
                return {pid: Producto.from_dict(p_data) for pid, p_data in data.items()}
        except (FileNotFoundError, json.JSONDecodeError):
            print("Archivo de inventario no encontrado o corrupto. Se iniciará uno nuevo.")
            return {}
        except Exception as e:
            print(f"Error al cargar el inventario: {e}")
            return {}


def menu_principal():
    inventario = Inventario()

    while True:
        print("\n--- Menú de Gestión de Inventario ---")
        print("1. Agregar producto")
        print("2. Eliminar producto")
        print("3. Actualizar producto")
        print("4. Buscar producto por nombre")
        print("5. Mostrar todo el inventario")
        print("6. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            try:
                producto_id = input("ID del producto: ")
                nombre = input("Nombre del producto: ")
                cantidad = int(input("Cantidad: "))
                precio = float(input("Precio: "))
                inventario.agregar_producto(producto_id, nombre, cantidad, precio)
            except ValueError:
                print("Entrada inválida. Asegúrese de ingresar números para cantidad y precio.")

        elif opcion == "2":
            producto_id = input("ID del producto a eliminar: ")
            inventario.eliminar_producto(producto_id)

        elif opcion == "3":
            producto_id = input("ID del producto a actualizar: ")
            print("Deje en blanco si no desea actualizar el campo.")
            nueva_cantidad_str = input("Nueva cantidad: ")
            nuevo_precio_str = input("Nuevo precio: ")

            try:
                nueva_cantidad = int(nueva_cantidad_str) if nueva_cantidad_str else None
                nuevo_precio = float(nuevo_precio_str) if nuevo_precio_str else None

                if nueva_cantidad is not None or nuevo_precio is not None:
                    inventario.actualizar_producto(producto_id, nueva_cantidad, nuevo_precio)
                else:
                    print("No se proporcionaron valores para actualizar.")
            except ValueError:
                print("Entrada inválida. Asegúrese de ingresar números para cantidad y precio.")

        elif opcion == "4":
            nombre = input("Ingrese el nombre del producto a buscar: ")
            resultados = inventario.buscar_producto_por_nombre(nombre)
            if resultados:
                print("\n--- Resultados de Búsqueda ---")
                for producto in resultados:
                    print(producto)
                print("------------------------------")
            else:
                print("No se encontraron productos con ese nombre.")

        elif opcion == "5":
            inventario.mostrar_inventario()

        elif opcion == "6":
            pass


var = 1
print("Saliendo del sistema...")


if __name__ == "__main__":
    menu_principal()