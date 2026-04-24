import flet as ft

def main(page: ft.Page):
    page.bgcolor = ft.Colors.WHITE_24
    page.window.width = 680
    page.window.height = 480

    page.window.resizable = False

    page.window.top = 150
    page.window.left = 250

    card = ft.Card(
        content=ft.Container(
            shadow=ft.BoxShadow(blur_radius=10, spread_radius=4, color=ft.Colors.BLACK_26, offset=ft.Offset(10, 10),),
            bgcolor=ft.Colors.BLACK_12,
            padding=5,
            content=ft.Column([
                ft.Row([
                    ft.Text("Máquina: " + "69", color=ft.Colors.GREEN_600),
                    ft.Container(expand=True),
                    ft.Text("OP: " + "001199", color=ft.Colors.GREEN_200),
                    ft.Text("  |  "),
                    ft.Text("Código: " + "6100033", color=ft.Colors.GREEN_200)
                ]),
                ft.Row([
                    ft.Text("30" + "%", color=ft.Colors.RED_500),
                    ft.ProgressBar(
                        width=400, height=15, value=0.4,
                        bgcolor=ft.Colors.WHITE,
                        color=ft.Colors.ORANGE_500
                        ),
                    ft.Container(expand=True),
                    ft.Container(
                        bgcolor="transparent",
                        padding=0,
                        content=ft.TextField(
                            width=60,
                            value="",
                            hint_text="atual",
                            color=ft.Colors.ORANGE_200,
                            border=ft.InputBorder.NONE,
                            bgcolor="transparent",
                            content_padding=0,
                            filled=False,
                            text_size=14,
                            text_align=ft.TextAlign.RIGHT
                        )
                    ),
                    ft.Text("/"),
                    ft.Container(
                        bgcolor="transparent",
                        padding=0,
                        content=ft.TextField(
                            width=60,
                            value="",
                            hint_text="alvo",
                            color=ft.Colors.ORANGE_800,
                            border=ft.InputBorder.NONE,
                            bgcolor="transparent",
                            content_padding=0,
                            filled=False,
                            text_size=14
                        )
                    ),
                    ft.Text("PÇS", size=8)
                ]),
                ft.Row([
                    ft.Container(expand=True),
                    ft.Text("450", color=ft.Colors.GREEN_100),
                    ft.Text("produzidos!", size=12, color=ft.Colors.GREEN_600),
                    ft.Container(expand=True),
                    ft.Button("Abrir OP")
                ])
        ])

        )
    )

    page.add(card)



ft.run(main)