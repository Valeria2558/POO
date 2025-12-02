import tkinter as tk
from tkinter import ttk
from datetime import datetime

historial = []
contador_id = 1

def guardar_operacion(operacion, resultado):
    global contador_id
    fecha = datetime.now().strftime("%Y-%m-%d")
    historial.append({
        "id": contador_id,
        "fecha": fecha,
        "operacion": operacion,
        "resultado": resultado
    })
    contador_id += 1


def mostrar_historial():
    ventana_hist = tk.Toplevel()
    ventana_hist.title("Operaciones")
    ventana_hist.geometry("450x350")

    title = tk.Label(ventana_hist, text="Calculadora Básica", font=("Arial", 16))
    title.pack(pady=5)

    subtitulo = tk.Label(ventana_hist, text=".: Listado de las Operaciones :.", font=("Arial", 12))
    subtitulo.pack(pady=5)

    frame_texto = tk.Frame(ventana_hist)
    frame_texto.pack()

    texto = tk.Text(frame_texto, width=50, height=10, font=("Arial", 11))
    texto.pack()

    for item in historial:
        texto.insert(tk.END,
            f"Operacion: {item['id']} ID:{item['id']} Fecha de Creación: {item['fecha']}\n"
            f"Operacion: {item['operacion']}={item['resultado']:.2f}\n\n"
        )

    texto.config(state="disabled")

    tk.Button(ventana_hist, text="Volver", command=ventana_hist.destroy).pack(pady=10)


def calcular(operador):
    try:
        n1 = float(entry1.get())
        n2 = float(entry2.get())

        if operador == "+":
            resultado = n1 + n2
        elif operador == "-":
            resultado = n1 - n2
        elif operador == "x":
            resultado = n1 * n2
        elif operador == "/":
            if n2 == 0:
                resultado_label.config(text="No se puede dividir entre 0")
                return
            resultado = n1 / n2

        operacion_texto = f"{n1}{operador}{n2}"

        resultado_label.config(text=f"Resultado: {resultado:.2f}")

 
        guardar_operacion(operacion_texto, resultado)

    except ValueError:
        resultado_label.config(text="Ingrese números válidos")


root = tk.Tk()
root.title("Calculadora Básica")
root.geometry("350x350")

titulo = tk.Label(root, text="Calculadora Básica", font=("Arial", 16))
titulo.pack(pady=10)

frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(frame, text="Número 1:").grid(row=0, column=0, padx=5, pady=5)
entry1 = tk.Entry(frame)
entry1.grid(row=0, column=1)

tk.Label(frame, text="Número 2:").grid(row=1, column=0, padx=5, pady=5)
entry2 = tk.Entry(frame)
entry2.grid(row=1, column=1)

frame_btn = tk.Frame(root)
frame_btn.pack(pady=10)

tk.Button(frame_btn, text="+", width=5, command=lambda: calcular("+")).grid(row=0, column=0, padx=5)
tk.Button(frame_btn, text="-", width=5, command=lambda: calcular("-")).grid(row=0, column=1, padx=5)
tk.Button(frame_btn, text="x", width=5, command=lambda: calcular("x")).grid(row=0, column=2, padx=5)
tk.Button(frame_btn, text="/", width=5, command=lambda: calcular("/")).grid(row=0, column=3, padx=5)

resultado_label = tk.Label(root, text="Resultado:", font=("Arial", 14))
resultado_label.pack(pady=15)

tk.Button(root, text="Ver Historial", width=20, command=mostrar_historial).pack(pady=5)

root.mainloop()
