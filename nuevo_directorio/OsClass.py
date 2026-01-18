import os


# Obtener el directorio de trabajo actual
current_directory = os.getcwd()
print("Directorio actual:", current_directory)


# Crear un nuevo directorio
new_directory = os.path.join(current_directory, "nuevo_directorio")
os.mkdir(new_directory)
print("Directorio creado:", new_directory)


# Listar los archivos en el directorio actual
files_in_directory = os.listdir(current_directory)
print("Archivos en el directorio:", files_in_directory)