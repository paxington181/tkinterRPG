import customtkinter as ctk
from PIL import Image
from numbers import number

tile_image = ctk.CTkImage(light_image = Image.open("assets/32px_clear.png"), dark_image = Image.open("assets/32px_clear.png"), size = (32, 32))
player_image = ctk.CTkImage(light_image= Image.open("assets/32mainchar.png"), dark_image = Image.open("assets/32mainchar.png"), size = (32, 32))


class world_frame(ctk.CTkFrame):
    def __init__(self, player_x, player_y):
        super().__init__()
        self.player_x = player_x
        self.player_y = player_y
        self.row_1 = self.get_row_data((self.player_x - 5), self.player_y)
        self.row_2 = self.get_row_data((self.player_x - 4), self.player_y)
        self.row_3 = self.get_row_data((self.player_x - 3), self.player_y)
        self.row_4 = self.get_row_data((self.player_x - 2), self.player_y)
        self.row_5 = self.get_row_data((self.player_x - 1), self.player_y)
        self.row_6 = self.get_row_data(self.player_x, self.player_y)
        self.row_7 = self.get_row_data((self.player_x + 1), self.player_y)
        self.row_8 = self.get_row_data((self.player_x + 2), self.player_y)
        self.row_9 = self.get_row_data((self.player_x + 3), self.player_y)
        self.row_10 = self.get_row_data((self.player_x + 4), self.player_y)
        self.row_11 = self.get_row_data((self.player_x + 5), self.player_y)

    def get_row_data(x, y):
        return [[x, (y - 5)], [x, (y - 4)], [x, (y - 3)], [x, (y - 2)], [x, (y - 1)], [x, y], [x, (y + 1)], [x, (y + 2)], [x, (y + 3)], [x, (y + 4)], [x, (y + 5)]]



class App(ctk.CTk):
    def __init__(self):
        super().__init__()
    print("Hello world")


app = App()
app.mainloop()
