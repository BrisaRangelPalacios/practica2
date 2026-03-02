import flet as ft

def main(page: ft.Page):
    page.title = "Formulario de Registro de Eventos"
    page.padding = 20
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    def mostrar_resumen(e):
        if nombre_evento.value.strip() == "":
            resumen.value = " Error: El nombre del evento no puede estar vacío."
            resumen.color = ft.Colors.RED
        else:
            resumen.value = (
                f" Resumen del Evento\n\n"
                f"Nombre: {nombre_evento.value}\n"
                f"Tipo: {tipo_evento.value}\n"
                f"Modalidad: {modalidad.value}\n"
                f"Inscripción previa: {'Sí' if inscripcion.value else 'No'}\n"
                f"Duración: {int(duracion.value)} horas"
            )
            resumen.color = ft.Colors.BLUE
        page.update()

    titulo = ft.Text(
        value="Formulario de Registro de Eventos",
        size=30,
        weight=ft.FontWeight.BOLD,
        text_align=ft.TextAlign.CENTER
    )

    nombre_evento = ft.TextField(
        label="Nombre del evento",
        hint_text="Ej: Congreso de Tecnología",
        width=400
    )

    tipo_evento = ft.Dropdown(
        label="Tipo de evento",
        options=[
            ft.dropdown.Option("Conferencia"),
            ft.dropdown.Option("Taller"),
            ft.dropdown.Option("Reunión"),
        ],
        value="Conferencia",
        width=400
    )

    modalidad = ft.RadioGroup(
        value="Presencial",
        content=ft.Row(
            [
                ft.Radio(value="Presencial", label="Presencial"),
                ft.Radio(value="Virtual", label="Virtual"),
            ],
            alignment=ft.MainAxisAlignment.CENTER
        )
    )

    inscripcion = ft.Checkbox(
        label="¿Requiere inscripción previa?",
        value=False
    )

    duracion = ft.Slider(
        min=1,
        max=8,
        divisions=7,
        label="{value} horas",
        value=1,
        width=400
    )

    boton = ft.ElevatedButton(
        content=ft.Text("Mostrar resumen", color=ft.Colors.WHITE),
        bgcolor=ft.Colors.RED,
        on_click=mostrar_resumen,
        style=ft.ButtonStyle(
            shape=ft.RoundedRectangleBorder(radius=12),
            padding=20
        )
    )

    resumen = ft.Text(
        value="",
        size=16,
        weight=ft.FontWeight.W_500,
        color=ft.Colors.BLUE,
        text_align=ft.TextAlign.CENTER,
        selectable=True,
        no_wrap=False,
        width=300
    )

    formulario = ft.Container(
        content=ft.Column(
            [
                titulo,
                nombre_evento,
                tipo_evento,
                ft.Text("Modalidad:", text_align=ft.TextAlign.CENTER),
                modalidad,
                inscripcion,
                ft.Text("Duración estimada (horas):", text_align=ft.TextAlign.CENTER),
                duracion,
                boton,
                ft.Divider(),
                resumen
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=18
        ),
        padding=30,
        bgcolor=ft.Colors.GREY_100,
        border_radius=15,
        width=500
    )

    page.add(formulario)

ft.app(target=main)