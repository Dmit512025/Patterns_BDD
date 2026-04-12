import random
import string

class NoteFactory:
    @staticmethod
    def _random_string(length=10):
        letters = string.ascii_lowercase
        return ''.join(random.choice(letters) for i in range(length))

    @staticmethod
    def create_valid_note():
        return {
            "title": f"Test Title {NoteFactory._random_string(5)}",
            "content": f"This is a test content {NoteFactory._random_string(10)}"
        }

    @staticmethod
    def create_invalid_note_missing_title():
        return {
            "content": "Content without title"
        }

    @staticmethod
    def create_invalid_note_empty_payload():
        return {}

    @staticmethod
    def create_update_payload():
        return {
            "title": f"Updated Title {NoteFactory._random_string(5)}",
            "content": "Updated content"
        }