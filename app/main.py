import flet as ft

def main(page: ft.Page):
    page.title = "Inventario de Productos"

    nombre = ft.TextField(label="Nombre del producto", width=400)
    precio = ft.TextField(label="Precio", width=400, keyboard_type=ft.KeyboardType.NUMBER)
    cantidad = ft.TextField(label="Cantidad", width=400, keyboard_type=ft.KeyboardType.NUMBER)

    resultado = ft.Column()

    def calcular(e):
        if not nombre.value:
            page.open(ft.SnackBar(ft.Text("Ingresa el nombre del producto")))
            return
        try:
            p = float(precio.value)
            c = int(cantidad.value)
        except:
            page.open(ft.SnackBar(ft.Text("Precio y cantidad deben ser números")))
            return

        total = p * c

        resultado.controls = [
            ft.Divider(),
            ft.Text("Resumen del producto", size=20, weight=ft.FontWeight.BOLD),
            ft.Text(f"Producto: {nombre.value}", size=16),
            ft.Text(f"Precio: ${p:.2f}", size=16),
            ft.Text(f"Cantidad: {c}", size=16),
            ft.Text(f"Total: ${total:.2f}", size=18, weight=ft.FontWeight.BOLD, color=ft.Colors.GREEN),
        ]
        page.update()

    boton = ft.ElevatedButton("Calcular Total", on_click=calcular, width=400)

    page.add(
        ft.Text("Registro de Producto", size=24, weight=ft.FontWeight.BOLD),
        nombre,
        precio,
        cantidad,
        boton,
        resultado
    )

ft.run(main)