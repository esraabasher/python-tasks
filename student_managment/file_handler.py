import os

# Todo: Handle latin-1 encoding in file writing 

class FileHandler:
    def __init__(self, file_path):
        self.file_path = file_path
        self.ensure_file_exists()

    def ensure_file_exists(self):
        """Create the file if it doesn't exist."""
        if not os.path.exists(self.file_path):
            open(self.file_path, "a").close()

    def write_all(self, data):
        """Write all data to the file."""
        try:
            with open(self.file_path, "w", encoding="charmap") as file:
                file.writelines(data)
        except Exception as e:
            print(f"Error writing to file: {e}")

    def read_all(self):
        """Read all data from the file."""
        try:
            with open(self.file_path, "r", encoding="charmap") as file:
                return file.readlines()
        except Exception as e:
            print(f"Error reading from file: {e}")
            return []
