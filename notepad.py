import logging
import tkinter as tk
from tkinter import Text, Tk, filedialog, messagebox

import ttkbootstrap as ttk

from notepad_storage import NotepadStorageService

logger = logging.getLogger(__name__)


class Notepad:
    def __init__(self, root: Tk, storage_service: NotepadStorageService) -> None:
        self.root: Tk = root
        self.__storage_service: NotepadStorageService = storage_service
        self.file_path: str | None = None

        self.root.title("Marek's Modern Notepad")
        # Set window size
        self.root.geometry("600x400")

        # Setup and resize the main window
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(0, weight=1)

        # Create a container to house of textarea
        text_frame: ttk.Frame = ttk.Frame(self.root, padding="10 10 10 10")
        text_frame.grid(row=0, column=0, sticky="NSEW")
        text_frame.grid_rowconfigure(0, weight=1)
        text_frame.grid_columnconfigure(0, weight=1)

        # Create the textarea and place it into the notepad container
        self.text_area: Text = Text(
            text_frame, wrap="word", undo=True, font=("TkDefaultFont", 12)
        )
        self.text_area.grid(row=0, column=0, sticky="NSEW")

        # Create a scrollbar and place it next to the textarea into the notepad container
        scrollbar: ttk.Scrollbar = ttk.Scrollbar(
            text_frame, orient=tk.VERTICAL, command=self.text_area.yview
        )
        scrollbar.grid(row=0, column=1, sticky="NS")
        self.text_area["yscrollcommand"] = scrollbar.set

        # Create a buttons container and place it below our notepad container
        self.button_frame: ttk.Frame = ttk.Frame(self.root, padding="10 0 10 10")
        self.button_frame.grid(row=1, column=0, sticky="EW")

        # Setup the save file button and place it into the buttons container
        self.save_button: ttk.Button = ttk.Button(
            self.button_frame, text="Save", command=self.__save_file
        )
        self.save_button.pack(side=tk.LEFT, padx=(0, 5))

        # Setup the load file button and place it into the buttons container
        self.load_button: ttk.Button = ttk.Button(
            self.button_frame,
            text="Load",
            command=self.__load_file,
            bootstyle="outline",
        )
        self.load_button.pack(side=tk.LEFT)

    def __save_file(self) -> None:
        content = self.text_area.get(1.0, tk.END).strip("\n\n")
        logger.debug(f"Saveing: {content}")

        # Confirm saving empty file
        if not len(content.strip("\n")):
            save_empty = messagebox.askyesno(
                message="Are you sure you want to save an empty file?",
                title="Save empty file",
            )
            if not save_empty:
                # User cancelled file saving
                return

        # Ask for the file path if we are not editing an existing file
        if not self.file_path:
            self.file_path = filedialog.asksaveasfilename(
                defaultextension=".txt",
                filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
            )
            if not self.file_path:
                # User cancelled file saving
                return

        try:
            self.__storage_service.save_file(self.file_path, content)

            logger.debug(f"File saved to: {self.file_path}")
        except IOError as e:
            logger.debug(f"Error saving file: {e}")

    def __load_file(self) -> None:
        prev_file_path = self.file_path
        self.file_path = filedialog.askopenfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
        )
        # User cancelled file opening or we tryed to open the current file
        if not self.file_path or self.file_path == prev_file_path:
            return

        try:
            content = self.__storage_service.load_file(self.file_path)

            # Clear existing content
            self.text_area.delete(1.0, tk.END)
            # Insert new content
            self.text_area.insert(tk.INSERT, content)

            logger.debug(f"File loaded from: {self.file_path}")
        except IOError as e:
            logger.debug(f"Error loading file: {e}")

    def run(self) -> None:
        self.root.mainloop()
