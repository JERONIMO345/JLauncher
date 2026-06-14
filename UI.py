import customtkinter as ctk

def CreateButton(window, command, text, width, height, posx, posy, state):
    button = ctk.CTkButton(window, width, height, text=text, command=command, state=state)
    button.place(x=posx, y=posy)

def CreateDropDown(window, width, height, values, posx, posy):
    dropdown = ctk.CTkComboBox(master=window, width=width, height=height, values=values)
    dropdown.place(x=posx, y=posy)
    return dropdown

def CreateInput(window, placeholder, width, height, posx, posy):
    entry = ctk.CTkEntry(window, placeholder_text=placeholder, width=width, height=height)
    entry.place(x=posx, y=posy)
    return entry