import customtkinter as ctk
from PIL import Image
from numbers import number

tile_image = ctk.CTkImage(light_image = Image.open("assets/32px_clear.png"), dark_image = Image.open("assets/32px_clear.png"), size = (32, 32))
player_image = ctk.CTkImage(light_image= Image.open("assets/32mainchar.png"), dark_image = Image.open("assets/32mainchar.png"), size = (32, 32))


class world_frame(ctk.CTkFrame):
    pass

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
    print("Hello world")


app = App()
app.mainloop()
