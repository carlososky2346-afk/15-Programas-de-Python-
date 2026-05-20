import tkinter as tk
ventana = tk.Tk()
ventana.title("Programa 15")
ventana.geometry("400x300")
lista= ["ordenador, teclado, raton"]
tk.Label(ventana, text=lista).pack()
ventana.mainloop()