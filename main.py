import customtkinter as ctk
import UI
import launcher
import platform

# Configuración global
# ctk.set_appearance_mode("dark")      # "light" o "dark"
# ctk.set_default_color_theme("blue")  # blue, green, dark-blue

# Ventana principal

app = ctk.CTk()
app.title("JLauncher")
app.geometry("400x300")
app.resizable(False, False)

versions = launcher.GetVersions()
entry = UI.CreateInput(app, "Insert your username...", 185, 30, 10, 12)

v = UI.CreateDropDown(app, 185, 29, versions, 205, 13)

def GetSelectedVersion():
    version = v.get()
    username = entry.get()
    print(version)
    launcher.Play(version, username)
    return version

def GetSelectedVersionInstall():
    version = v.get()
    print(version)
    launcher.Install(version)
    return version

def Forge():
    directory = launcher.GetDirectory()
    version = v.get()
    print(type(version))
    print(version)
    print(int(version))
    # integer_version = int(version)
    # print(type(integer_version))
    # print(integer_version)
    # if int(version) < 1.14: 
    #     print("Menor")
    # launcher.InstallForge(version, directory)

def Fabric():
    directory = launcher.GetDirectory()
    version = v.get()
    launcher.InstallFabric(version, directory)

UI.CreateButton(app, GetSelectedVersion, "Play!", 381, 50, 10, 240, "enabled")
UI.CreateButton(app, GetSelectedVersionInstall, "Install", 185, 50, 10, 178, "enabled")
UI.CreateButton(app, Forge, "Install Forge", 185, 50, 205, 178, "enabled")#--
UI.CreateButton(app, launcher.OpenFolderMain, "Folder Main", 185, 50, 10, 117, "enabled")
UI.CreateButton(app, Fabric, "Install Fabric", 185, 50, 205, 117, "enabled")
UI.CreateButton(app, launcher.OpenFolderTexture, "Folder Textures", 185, 50, 10, 56, "enabled")
UI.CreateButton(app, launcher.OpenFolderMods, "Folder Mods", 185, 50, 205, 56, "enabled")

app.mainloop()