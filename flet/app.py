import flet as ft
FILAS = 8
COLUMNAS = 8
TOTAL_BITS = FILAS * COLUMNAS 

COLOR_APAGADO = "#FF2A00"   
COLOR_ENCENDIDO = "#39FF14"  
TAMANO_CELDA = 40


def main(page: ft.Page):
    page.title = "Editor de Sprites 8x8"
    page.theme_mode = ft.ThemeMode.DARK
    page.window_width = 560
    page.window_height = 760
    page.window_resizable = False
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.padding = 20

    
    botones = []

    grid = ft.GridView(
        expand=False,
        width=TAMANO_CELDA * COLUMNAS + (COLUMNAS - 1) * 4,
        height=TAMANO_CELDA * FILAS + (FILAS - 1) * 4,
        runs_count=COLUMNAS,
        max_extent=TAMANO_CELDA,
        child_aspect_ratio=1,
        spacing=4,
        run_spacing=4,
    )

    for fila in range(FILAS):
        for columna in range(COLUMNAS):
            celda = ft.Container(
                bgcolor=COLOR_APAGADO,
                border_radius=6,
                ink=True,
                border=ft.border.all(1, "#455A64"),
            )
            botones.append(celda)
            grid.controls.append(celda)


    texto_hex_actual = ft.Text(
        value="0" * 16,
        size=26,
        weight=ft.FontWeight.BOLD,
        font_family="Consolas",
        color=COLOR_ENCENDIDO,
        selectable=True,
    )

    campo_hex = ft.TextField(
        label="Codigo Hexadecimal (16 digitos)",
        hint_text="Ej: 1A2B3C4D5E6F0000",
        max_length=16,
        border_color="#455A64",
    )

    mensaje_error = ft.Text(value="", color="red400", size=12)


    def leer_matriz_a_binario():
        bits = []
        for celda in botones:
            if celda.bgcolor == COLOR_ENCENDIDO:
                bits.append("1")
            else:
                bits.append("0")
        return "".join(bits)

    def binario_a_hex(cadena_binaria):
        valor_entero = int(cadena_binaria, 2)
        return format(valor_entero, "016X")

    def actualizar_hex_desde_pantalla():
        binario = leer_matriz_a_binario()
        texto_hex_actual.value = binario_a_hex(binario)
        page.update()

    def alternar_pixel(e):
        celda = e.control
        if celda.bgcolor == COLOR_APAGADO:
            celda.bgcolor = COLOR_ENCENDIDO
        else:
            celda.bgcolor = COLOR_APAGADO
        actualizar_hex_desde_pantalla()

    for celda in botones:
        celda.on_click = alternar_pixel

 
    DIGITOS_HEX_VALIDOS = set("0123456789ABCDEF")

    def validar_hex(texto):
        if len(texto) == 0 or len(texto) > 16:
            return False
        return all(c in DIGITOS_HEX_VALIDOS for c in texto.upper())

    def hex_a_binario_64(texto_hex):
        valor_entero = int(texto_hex, 16)
        return format(valor_entero, "064b")

    def cargar_hex_en_pantalla(e):
        texto = campo_hex.value.strip().upper() if campo_hex.value else ""

        if not validar_hex(texto):
            mensaje_error.value = (
                "Entrada invalida: usa solo 0-9 y A-F (maximo 16 caracteres)."
            )
            page.update()
            return

        mensaje_error.value = ""
        binario = hex_a_binario_64(texto)

   
        for celda, bit in zip(botones, binario):
            celda.bgcolor = COLOR_ENCENDIDO if bit == "1" else COLOR_APAGADO

        texto_hex_actual.value = format(int(binario, 2), "016X")
        page.update()

    boton_cargar = ft.FilledButton(
        text="Cargar Hex",
        icon="upload",
        on_click=cargar_hex_en_pantalla,
    )

    def limpiar_todo(e):
        for celda in botones:
            celda.bgcolor = COLOR_APAGADO
        campo_hex.value = ""
        mensaje_error.value = ""
        actualizar_hex_desde_pantalla()

    boton_limpiar = ft.OutlinedButton(
        text="Limpiar",
        icon="delete_outline",
        on_click=limpiar_todo,
    )

  
    page.add(
        ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Text(
                    "Editor de Sprites 8x8",
                    size=22,
                    weight=ft.FontWeight.BOLD,
                ),
                ft.Text(
                    "Electronica Digital - CUL",
                    size=12,
                    color="grey500",
                ),
                ft.Divider(),
                grid,
                ft.Container(height=10),
                ft.Row(
                    alignment=ft.MainAxisAlignment.CENTER,
                    controls=[ft.Text("HEX:", size=16), texto_hex_actual],
                ),
                ft.Container(height=15),
                campo_hex,
                mensaje_error,
                ft.Row(
                    alignment=ft.MainAxisAlignment.CENTER,
                    controls=[boton_cargar, boton_limpiar],
                ),
            ],
        )
    )

    actualizar_hex_desde_pantalla()

if __name__ == "__main__":
    import os

    ft.app(
        target=main,
        port=int(os.environ.get("PORT", 8550)),
        view=ft.AppView.WEB_BROWSER
    )