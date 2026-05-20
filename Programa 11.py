import tkinter as tk
ventana = tk.Tk()
ventana.title("Programa 11")
ventana.geometry("400x300")
tk.Label(ventana, text="Introduzca el Dividendo: ").pack()
dividendo=tk.Entry(ventana)
dividendo.pack()
tk.Label(ventana, text="Introduzca el Divisor: "). pack()
divisor=tk.Entry(ventana) 
divisor.pack()
resultado=tk.Button(
ventana,
text = "Dividir",
command=lambda: resultado.config(
    text="Resultado: " + str(
        float(dividendo.get())/float(divisor.get())
)
)
)
resultado.pack()
ventana.mainloop()