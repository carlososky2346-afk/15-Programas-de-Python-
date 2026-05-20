import tkinter as tk
ventana = tk.Tk()
ventana.title("Programa 12")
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
        round(float(dividendo.get())/float(divisor.get()),1)
)
)
)
resultado.pack()
ventana.mainloop()