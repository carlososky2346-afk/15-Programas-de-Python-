import tkinter as tk
ventana = tk.Tk()
ventana.title("Programa 8")
ventana.geometry("400x300")
tk.Label(ventana, text="Introduzca el multiplicado: ").pack()
multiplicado=tk.Entry(ventana)
multiplicado.pack()
tk.Label(ventana, text="Introduzca el multiplicador: "). pack()
multiplicador=tk.Entry(ventana) 
multiplicador.pack()
resultado=tk.Button(
ventana,
text = "Multiplicar",
command=lambda: resultado.config(
    text="Resultado: " + str(
        int(multiplicado.get())*int(multiplicador.get())
)
)
)
resultado.pack()
ventana.mainloop()