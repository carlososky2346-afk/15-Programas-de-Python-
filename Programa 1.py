import tkinter as tk
ventana = tk.Tk()
ventana.title( "Programa 1")
ventana.geometry("400x300")
tk.Label (ventana, text="¡Hola Time of software!").pack()
tk.Label(ventana, text="Este es mi primer programa en Python").pack()
ventana.mainloop()