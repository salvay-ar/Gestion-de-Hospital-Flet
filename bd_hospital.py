import flet as ft
from datetime import date

# =========================
# DATOS DE EJEMPLO
# =========================

paciente = {
    "id": "P001",
    "nombre": "Juan",
    "apellido": "Pérez",
    "dni": "40111222",
    "fecha_nacimiento": "12/03/1995",
    "sexo": "Masculino",
    "telefono": "351555444",
    "direccion": "Av. Siempre Viva 123",
    "email": "juanperez@gmail.com",
    "grupo_sanguineo": "O+",
    "antecedentes": "Hipertensión - Alergia a penicilina"
}

historial_medico = [
    {
        "fecha": "10/05/2026",
        "diagnostico": "Gripe",
        "observaciones": "Reposo y medicación"
    },
    {
        "fecha": "22/01/2026",
        "diagnostico": "Control general",
        "observaciones": "Paciente estable"
    }
]


# =========================
# APP PRINCIPAL
# =========================

def main(page: ft.Page):

    page.title = "Sistema Hospitalario"
    page.theme_mode = ft.ThemeMode.DARK
    page.scroll = "adaptive"
    page.padding = 20
    page.window_width = 1400
    page.window_height = 850

    # =========================
    # TABLA PACIENTE
    # =========================

    tabla_paciente = ft.DataTable(
        columns=[
            ft.DataColumn(ft.Text("Campo")),
            ft.DataColumn(ft.Text("Información")),
        ],
        rows=[
            ft.DataRow(cells=[
                ft.DataCell(ft.Text("ID Paciente")),
                ft.DataCell(ft.Text(paciente["id"]))
            ]),
            ft.DataRow(cells=[
                ft.DataCell(ft.Text("Nombre")),
                ft.DataCell(ft.Text(paciente["nombre"]))
            ]),
            ft.DataRow(cells=[
                ft.DataCell(ft.Text("Apellido")),
                ft.DataCell(ft.Text(paciente["apellido"]))
            ]),
            ft.DataRow(cells=[
                ft.DataCell(ft.Text("DNI")),
                ft.DataCell(ft.Text(paciente["dni"]))
            ]),
            ft.DataRow(cells=[
                ft.DataCell(ft.Text("Fecha Nacimiento")),
                ft.DataCell(ft.Text(paciente["fecha_nacimiento"]))
            ]),
            ft.DataRow(cells=[
                ft.DataCell(ft.Text("Sexo")),
                ft.DataCell(ft.Text(paciente["sexo"]))
            ]),
            ft.DataRow(cells=[
                ft.DataCell(ft.Text("Teléfono")),
                ft.DataCell(ft.Text(paciente["telefono"]))
            ]),
            ft.DataRow(cells=[
                ft.DataCell(ft.Text("Dirección")),
                ft.DataCell(ft.Text(paciente["direccion"]))
            ]),
            ft.DataRow(cells=[
                ft.DataCell(ft.Text("Email")),
                ft.DataCell(ft.Text(paciente["email"]))
            ]),
            ft.DataRow(cells=[
                ft.DataCell(ft.Text("Grupo Sanguíneo")),
                ft.DataCell(ft.Text(paciente["grupo_sanguineo"]))
            ]),
            ft.DataRow(cells=[
                ft.DataCell(ft.Text("Antecedentes")),
                ft.DataCell(ft.Text(paciente["antecedentes"]))
            ]),
        ],
    )

    # =========================
    # TABLA HISTORIAL MÉDICO
    # =========================

    historial_rows = []

    for h in historial_medico:
        historial_rows.append(
            ft.DataRow(
                cells=[
                    ft.DataCell(ft.Text(h["fecha"])),
                    ft.DataCell(ft.Text(h["diagnostico"])),
                    ft.DataCell(ft.Text(h["observaciones"])),
                ]
            )
        )

    tabla_historial = ft.DataTable(
        columns=[
            ft.DataColumn(ft.Text("Fecha")),
            ft.DataColumn(ft.Text("Diagnóstico")),
            ft.DataColumn(ft.Text("Observaciones")),
        ],
        rows=historial_rows
    )

    # =========================
    # FORMULARIO NUEVO DIAGNÓSTICO
    # =========================

    sintomas = ft.TextField(
        label="Síntomas",
        multiline=True,
        min_lines=2,
        max_lines=4
    )

    diagnostico = ft.TextField(
        label="Diagnóstico",
        multiline=True,
        min_lines=2,
        max_lines=4
    )

    observaciones = ft.TextField(
        label="Observaciones",
        multiline=True,
        min_lines=2,
        max_lines=4
    )

    # =========================
    # FORMULARIO TRATAMIENTO
    # =========================

    tratamiento = ft.TextField(label="Tratamiento indicado")

    medicamentos = ft.TextField(
        label="Medicamentos",
        multiline=True
    )

    indicaciones = ft.TextField(
        label="Indicaciones",
        multiline=True
    )

    observaciones_tratamiento = ft.TextField(
        label="Observaciones",
        multiline=True
    )

    fecha_inicio = ft.TextField(
        label="Fecha inicio",
        value=str(date.today())
    )

    fecha_fin = ft.TextField(
        label="Fecha finalización"
    )

    # =========================
    # FUNCIONES
    # =========================

    def guardar_diagnostico(e):

        nuevo = {
            "fecha": str(date.today()),
            "diagnostico": diagnostico.value,
            "observaciones": observaciones.value
        }

        historial_medico.append(nuevo)

        tabla_historial.rows.append(
            ft.DataRow(
                cells=[
                    ft.DataCell(ft.Text(nuevo["fecha"])),
                    ft.DataCell(ft.Text(nuevo["diagnostico"])),
                    ft.DataCell(ft.Text(nuevo["observaciones"])),
                ]
            )
        )

        sintomas.value = ""
        diagnostico.value = ""
        observaciones.value = ""

        page.snack_bar = ft.SnackBar(
            ft.Text("Diagnóstico guardado correctamente")
        )

        page.snack_bar.open = True
        page.update()

    def guardar_tratamiento(e):

        page.snack_bar = ft.SnackBar(
            ft.Text("Tratamiento guardado correctamente")
        )

        page.snack_bar.open = True
        page.update()

    # =========================
    # BOTONES
    # =========================

    btn_guardar_diagnostico = ft.ElevatedButton(
        "Guardar Diagnóstico",
        icon=ft.Icons.SAVE,
        bgcolor=ft.Colors.BLUE,
        color=ft.Colors.WHITE,
        on_click=guardar_diagnostico
    )

    btn_guardar_tratamiento = ft.ElevatedButton(
        "Guardar Tratamiento",
        icon=ft.Icons.MEDICAL_SERVICES,
        bgcolor=ft.Colors.GREEN,
        color=ft.Colors.WHITE,
        on_click=guardar_tratamiento
    )

    btn_actualizar_historial = ft.ElevatedButton(
        "Actualizar Historial Médico",
        icon=ft.Icons.UPDATE,
        bgcolor=ft.Colors.ORANGE,
        color=ft.Colors.WHITE
    )

    # =========================
    # DISEÑO
    # =========================

    informacion_paciente = ft.Container(
        content=ft.Column([
            ft.Text(
                "Información del Paciente",
                size=22,
                weight="bold"
            ),
            tabla_paciente
        ]),
        padding=15,
        border=ft.Border.all(1, ft.Colors.GREY_400),
        border_radius=10,
        expand=True
    )

    historial = ft.Container(
        content=ft.Column([
            ft.Text(
                "Historial Médico",
                size=22,
                weight="bold"
            ),
            tabla_historial
        ]),
        padding=15,
        border=ft.Border.all(1, ft.Colors.GREY_400),
        border_radius=10,
        expand=True
    )

    formulario_diagnostico = ft.Container(
        content=ft.Column([
            ft.Text(
                "Nuevo Diagnóstico",
                size=22,
                weight="bold"
            ),

            sintomas,
            diagnostico,
            observaciones,

            btn_guardar_diagnostico
        ]),
        padding=15,
        border=ft.Border.all(1, ft.Colors.BLUE_300),
        border_radius=10,
        expand=True
    )

    formulario_tratamiento = ft.Container(
        content=ft.Column([
            ft.Text(
                "Nuevo Tratamiento",
                size=22,
                weight="bold"
            ),

            tratamiento,
            medicamentos,
            indicaciones,
            observaciones_tratamiento,
            fecha_inicio,
            fecha_fin,

            ft.Row([
                btn_guardar_tratamiento,
                btn_actualizar_historial
            ])
        ]),
        padding=15,
        border=ft.Border.all(1, ft.Colors.GREEN_300),
        border_radius=10,
        expand=True
    )

    # =========================
    # LAYOUT GENERAL
    # =========================

    page.add(

        ft.Text(
            "Sistema de Flujo de Información Médica",
            size=30,
            weight="bold"
        ),

        ft.Row([
            informacion_paciente,
            historial
        ]),

        ft.Row([
            formulario_diagnostico,
            formulario_tratamiento
        ])
    )


# =========================
# EJECUCIÓN
# =========================

ft.run(main)
