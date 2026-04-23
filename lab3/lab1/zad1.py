import shutil


def copy_text_file():
    source_filename = input("Podaj nazwe pliku do skopiowania: ")
    destination_filename = "lab1zad1.txt"

    try:
        shutil.copyfile(source_filename, destination_filename)
        print(f"'{source_filename}' został skopiowany do '{destination_filename}'.")

    except FileNotFoundError:
        print(f"Plik '{source_filename}' nie istnieje")

if __name__ == "__main__":
    copy_text_file()