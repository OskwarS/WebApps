import shutil

def copy_image_file():
    source_filename = input("Podaj nazwę pliku graficznego do skopiowania (np. obraz.png): ")
    destination_filename = "lab1zad1.png"

    try:
        shutil.copyfile(source_filename, destination_filename)
        print(f"Plik '{source_filename}' został pomyślnie skopiowany do '{destination_filename}'.")

    except FileNotFoundError:
        print(f" Plik '{source_filename}' nie istnieje.")

if __name__ == "__main__":
    copy_image_file()