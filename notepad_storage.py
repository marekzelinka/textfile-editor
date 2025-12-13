from typing import Protocol


class NotepadStorageService(Protocol):
    def load_file(self, file_path: str) -> str: ...

    def save_file(self, file_path: str, content: str) -> None: ...


class NotepadTextFileStorage(NotepadStorageService):
    def load_file(self, file_path: str) -> str:
        with open(file_path) as file:
            content: str = file.read()
            return content

    def save_file(self, file_path: str, content: str) -> None:
        with open(file_path, "w") as file:
            file.write(content)
