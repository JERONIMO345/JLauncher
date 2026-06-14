import subprocess
import minecraft_launcher_lib as mll
from tkinter import messagebox
import os
import platform

def GetDirectory():
    directory = mll.utils.get_minecraft_directory()
    return directory

def GetVersions():
    directory_versions = GetDirectory()
    versions = mll.utils.get_available_versions(directory_versions)
    release_versions = [v["id"] for v in versions if v["type"] == "release"]

    versions_minecraft_list = []

    print("Versiones Release disponibles:")
    for version in release_versions:
        versions_minecraft_list.append(version)

    #print(versions_minecraft_list)
    return versions_minecraft_list

def Install(version):
    try:
        directory_install = GetDirectory()
        install = mll.install.install_minecraft_version(version=version, minecraft_directory=directory_install)
        messagebox.showinfo("Exitoso", "Proceso exitoso")
    except Exception as e:
        messagebox.showerror("Error!", e)

def Play(version, username):
    try:
        directory_play = GetDirectory()
        # options = mll.utils.generate_test_options()
        options = {
            "username": username,
            "uuid": "00000000000000000000000000000000",
            "token": "0",
            "jvmArguments": ["-Xmx2G"]
        }
        minecraft_command = mll.command.get_minecraft_command(version=version, minecraft_directory=directory_play, options=options)
        subprocess.run(minecraft_command)
    except Exception as e:
        messagebox.showerror("Error!", e)

def InstallForge(version_minecraft, path_minecraft):
    try:
        version_forge = mll.forge.find_forge_version(version_minecraft)
        mll.forge.install_forge_version(version_forge, path_minecraft)
        print(version_forge)
        messagebox.showinfo("Exitoso", f"Version: {version_forge} instalada exitosamente")
    except Exception as e:
        messagebox.showerror("Error!", e)

def InstallFabric(version_minecraft, path_minecraft):
    try:
        version_fabric = mll.fabric.get_latest_loader_version()
        mll.fabric.install_fabric(version_minecraft, path_minecraft, loader_version=version_fabric)
        print(version_fabric)
        messagebox.showinfo("Exitoso", f"Version: {version_fabric} instalada exitosamente")
    except Exception as e:
        messagebox.showerror("Error!", e)

def OpenFolderMain():
    drcty=GetDirectory()

    if platform.system() == "Windows":
        os.system(f"explorer {drcty}")
    elif platform.system() == "Linux":
        os.system(f"xdg-open {drcty}")

def OpenFolderMods():
    drcty=GetDirectory()

    if platform.system() == "Windows":
        os.system(f"explorer {drcty}\{'mods'}")
    elif platform.system() == "Linux":
        os.system(f"xdg-open {drcty}\{'mods'}")

def OpenFolderTexture():
    drcty=GetDirectory()

    if platform.system() == "Windows":
        os.system(f"explorer {drcty}\{'texturepacks'}")
    elif platform.system() == "Linux":
        os.system(f"xdg-open {drcty}\{'texturepacks'}")