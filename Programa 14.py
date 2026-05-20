import tkinter as tk
ventana = tk.Tk()
ventana.title("Programa 14")
ventana.geometry("400x300")
cadenaejemplo="Hola time of software\nEsto es una cadena\nmultilinea"
tk.Label(ventana, text=cadenaejemplo).pack()
ventana.mainloop()