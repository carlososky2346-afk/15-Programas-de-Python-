import tkinter as tk
ventana = tk.Tk()
ventana.title("Programa 7")
ventana.geometry("400x300")
tk.Label(ventana, text="Introduzca el primer minuendo: ").pack()
minuendo=tk.Entry(ventana)
minuendo.pack()
tk.Label(ventana, text="Introduzca el segundo sustraendo: "). pack()
sustraendo=tk.Entry(ventana) 
sustraendo.pack()
resultado=tk.Button(
ventana,
text = "Restar",
command=lambda: resultado.config(
    text="Resultado: " + str(
        float(minuendo.get())-float(sustraendo.get())
)
)
)
resultado.pack()
ventana.mainloop()