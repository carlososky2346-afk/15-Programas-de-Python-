import tkinter as tk
ventana = tk.Tk()
ventana.title("Programa 13")
ventana.geometry("400x300")
cadenaejemplo="Hola time of software"
tk.Label(ventana, text=cadenaejemplo).pack()
ventana.mainloop()