import tkinter as tk
ventana = tk.Tk()
ventana.title( "Programa 2") 
ventana.geometry("400x300")
tk.Label (ventana, text="1, 2 3 4 5").pack()
tk.Label (ventana, text="1, 2, 3, 4, 5").pack() 
ventana.mainloop()