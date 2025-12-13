import tkinter as tk

from notepad import Notepad
from notepad_storage import NotepadTextFileStorage


def main() -> None:
    root = tk.Tk()

    text_file_storage = NotepadTextFileStorage()
    app = Notepad(root=root, storage_service=text_file_storage)
    app.run()


if __name__ == "__main__":
    main()
