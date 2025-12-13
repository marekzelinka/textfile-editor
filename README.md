# Textfile Editor

A simple text notepad made using **tkinter** and **Python**, allows you to save and load text files.

## Overview

The **Textfile Editor** is a simple desktop application designed to help users edit and save textfiles.

## Features

- **User-Friendly Interface**: Leveraging `tkinter` and `ttkbootstrap` to display beautiful widgets.
- **Edit text**
- **Save text files**

## Usage

Run the main:

```sh
uv run main.py
```

After that you should see the application window pop up.

## Installation

This project uses the modern `pyproject.toml` standard for dependency management and requires the `uv` tool to manage the environment.

1.  **Ensure `uv` is installed** globally on your system. If not, follow the official installation guide for [`uv`](https://docs.astral.sh/uv/).

2.  **Clone the repository:**

    ```sh
    git clone https://github.com/marekzelinka/textfile-editor
    ```

3.  **Navigate to the project directory:**

    ```sh
    cd textfile-editor
    ```

4.  **Install dependencies** using `uv sync`, which reads from `pyproject.toml` and `uv.lock`:

    ```sh
    uv sync
    ```

## Technologies Used

- **Python** to write the program.
- **tkinter** for UI.
- **ttkbootstrap** for theming support.
- **UV** for project managment.
