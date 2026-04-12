import requests

class NotesApiClient:
    def __init__(self, base_url):
        self.base_url = base_url
        self.headers = {'Content-Type': 'application/json'}

    def create_note(self, payload):
        url = f"{self.base_url}/notes"
        response = requests.post(url, json=payload, headers=self.headers)
        return response

    def get_all_notes(self):
        url = f"{self.base_url}/notes"
        response = requests.get(url, headers=self.headers)
        return response

    def get_note_by_id(self, note_id):
        url = f"{self.base_url}/notes/{note_id}"
        response = requests.get(url, headers=self.headers)
        return response

    def update_note(self, note_id, payload):
        url = f"{self.base_url}/notes/{note_id}"
        response = requests.put(url, json=payload, headers=self.headers)
        return response

    def delete_note(self, note_id):
        url = f"{self.base_url}/notes/{note_id}"
        response = requests.delete(url, headers=self.headers)
        return response