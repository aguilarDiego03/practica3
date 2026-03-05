import flet as ft

def main(page: ft.Page):

    def calcular(e):
        try:
            cuenta = float(cuenta_input.value)
            porcentaje = slider.value

            propina = cuenta * porcentaje / 100
            total = cuenta + propina

            resultado.value = "Propina: " + str(round(propina, 2)) + "  Total: " + str(round(total, 2))
        except ValueError:
            resultado.value = "Error: Ingresa un número válido"
        
        page.update()

    cuenta_input = ft.TextField(label="Ingresa la cuenta")

    slider = ft.Slider(
        min=5,
        max=25,
        divisions=8,
        value=10,
        label="{value}%",
        on_change=calcular
    )

    resultado = ft.Text("Propina: 0  Total: 0")

    page.add(
        ft.Text("Calculadora de Propinas"),
        cuenta_input,
        slider,
        resultado
    )

if __name__ == "__main__":
    ft.app(target=main)