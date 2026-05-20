import tkinter as tk
ventana = tk.Tk()
ventana.title("Programa 5")
ventana.geometry("400x300")
tk.Label(ventana, text="Introduzca el primer sumando: ").pack()
sumando1=tk.Entry(ventana)
sumando1.pack()
tk.Label(ventana, text="Introduzca el segundo sumando: "). pack()
sumando2=tk.Entry(ventana) 
sumando2.pack()
resultado=tk.Button(
ventana,
text = "Sumar",
command=lambda: resultado.config(
    text="Resultado: " + str(
        float(sumando1.get())+float(sumando2.get())
)
)
)
resultado.pack()
ventana.mainloop()