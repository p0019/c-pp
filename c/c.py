import flet as ft
import math

def main(page: ft.Page):
    page.title = "เครื่องคิดเลข (Windows Style)"
    page.window_width, page.window_height = 360, 630
    page.window_resizable = False
    page.bgcolor = "#f0f2f5"

    first_number, operator = None, None
    new_entry = True

    display = ft.TextField(
        value="0", text_align=ft.TextAlign.RIGHT, read_only=True,
        height=90, border_color="transparent", bgcolor="#ffffff",
        border_radius=10, text_style=ft.TextStyle(size=42, weight=ft.FontWeight.W_400),
        content_padding=ft.padding.symmetric(horizontal=20)
    )

    def calculate():
        nonlocal first_number, operator, new_entry
        try:
            if operator and first_number is not None:
                second = float(display.value)
                if operator == "/" and second == 0:
                    return "Error"
                result = eval(f"{first_number}{operator}{second}")
                first_number = operator = None
                new_entry = True
                return str(int(result)) if result.is_integer() else str(result)
        except:
            return "Error"
        return display.value

    def button_clicked(e):
        nonlocal first_number, operator, new_entry
        data = e.control.data
        try:
            if data.isdigit():
                if display.value in ["0", "Error"] or new_entry:
                    display.value = data
                else:
                    display.value += data
                new_entry = False
            elif data == ".":
                if new_entry:
                    display.value = "0."
                    new_entry = False
                elif "." not in display.value:
                    display.value += "."
            elif data in "+-*/":
                first_number, operator = float(display.value), data
                new_entry = True
            elif data == "=":
                display.value = calculate()
            elif data == "C":
                first_number = operator = None
                display.value = "0"
                new_entry = True
            elif data == "CE":
                display.value = "0"
                new_entry = True
            elif data == "⌫":
                if not new_entry and display.value not in ["0", "Error"]:
                    display.value = display.value[:-1] if len(display.value) > 1 else "0"
            elif data == "±":
                if display.value not in ["0", "Error"]:
                    if display.value.startswith("-"):
                        display.value = display.value[1:]
                    else:
                        display.value = "-" + display.value
            elif data == "√":  # Scientific ปุ่มที่ 1
                val = float(display.value)
                display.value = "Error" if val < 0 else str(math.sqrt(val))
                new_entry = True
            elif data == "x²":  # Scientific ปุ่มที่ 2
                val = float(display.value)
                result = val ** 2
                display.value = str(int(result)) if result.is_integer() else str(result)
                new_entry = True
        except:
            display.value = "Error"
        page.update()

    def create_button(text, data, bgcolor="#424242", color="white"):
        return ft.ElevatedButton(
            text=text, data=data, on_click=button_clicked, expand=True, height=65,
            style=ft.ButtonStyle(
                bgcolor=bgcolor, color=color,
                shape=ft.RoundedRectangleBorder(radius=8),
                elevation=1,
                overlay_color="white10"
            )
        )

    # layout ปุ่ม
    buttons = [
        [("CE", "CE", "#9e9e9e"), ("C", "C", "#9e9e9e"), ("⌫", "⌫", "#9e9e9e"), ("/", "/", "#ff9f0a")],
        [("7", "7"), ("8", "8"), ("9", "9"), ("*", "*", "#ff9f0a")],
        [("4", "4"), ("5", "5"), ("6", "6"), ("-", "-", "#ff9f0a")],
        [("1", "1"), ("2", "2"), ("3", "3"), ("+", "+", "#ff9f0a")],
        [("±", "±", "#9e9e9e"), ("0", "0"), (".", ".", "#9e9e9e"), ("=", "=", "#ff9f0a")],
        [("√", "√", "#607d8b"), ("x²", "x²", "#607d8b")]  # ✅ แถวใหม่ปุ่ม Scientific
    ]

    rows = []
    for row in buttons:
        btns = []
        for item in row:
            if len(item) == 3:
                t, d, c = item
            else:
                t, d = item
                c = "#424242"
            btns.append(create_button(t, d, c))
        rows.append(ft.Row(btns, spacing=10))

    calculator = ft.Container(
        width=330, padding=20, border_radius=10, bgcolor="#ffffff",
        shadow=ft.BoxShadow(blur_radius=20, color="black12", offset=ft.Offset(0, 6)),
        content=ft.Column([display] + rows, spacing=12)
    )

    page.add(
        ft.Container(
            content=calculator,
            alignment=ft.alignment.center,
            expand=True
        )
    )

ft.app(target=main)
