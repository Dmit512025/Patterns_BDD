import sys
import os
# можно удалить после создания environment.py, но для надежности оставь
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

from behave import given, when, then
from pages.api_client import NotesApiClient
from factories.note_factory import NoteFactory

# --- Вспомогательные функции и Setup ---

def get_client(context):
    """Получает клиент из контекста или создает новый"""
    if not hasattr(context, 'client'):
        context.client = NotesApiClient(base_url="http://127.0.0.1:5000")
    return context.client

# --- Given Steps ---
@given('the API is available')
def step_api_available(context):
    pass

@given('I have a valid note payload')
def step_valid_payload(context):
    context.payload = NoteFactory.create_valid_note()

@given('I have an invalid note payload without title')
def step_invalid_payload(context):
    context.payload = NoteFactory.create_invalid_note_missing_title()

@given('the notes list is empty')
def step_list_empty(context):
    pass

@given('there are existing notes')
def step_existing_notes(context):
    client = get_client(context)
    for _ in range(2):
        payload = NoteFactory.create_valid_note()
        client.create_note(payload)

@given('I have a created note')
def step_created_note(context):
    client = get_client(context)
    payload = NoteFactory.create_valid_note()
    response = client.create_note(payload)
    assert response.status_code == 201 or response.status_code == 200, "Precondition failed"
    context.note_id = response.json().get('id')
    context.created_title = payload['title']

@given('I have a non-existent note ID')
def step_nonexistent_id(context):
    context.note_id = 999999

@given('I have a valid update payload')
def step_update_payload(context):
    context.payload = NoteFactory.create_update_payload()

# --- When Steps ---
@when('I send a request to create the note')
def step_create_note(context):
    client = get_client(context)
    context.response = client.create_note(context.payload)

@when('I send a request to get all notes')
def step_get_all_notes(context):
    client = get_client(context)
    context.response = client.get_all_notes()

@when('I send a request to get the note by its ID')
def step_get_note_by_id(context):
    client = get_client(context)
    context.response = client.get_note_by_id(context.note_id)

@when('I send a request to update the note by its ID')
def step_update_note(context):
    client = get_client(context)
    context.response = client.update_note(context.note_id, context.payload)

@when('I send a request to delete the note by its ID')
def step_delete_note(context):
    client = get_client(context)
    context.response = client.delete_note(context.note_id)

# --- Then Steps ---
@then('the response status code should be {status_code:d}')
def step_check_status_code(context, status_code):
    assert context.response.status_code == status_code, \
        f"Expected {status_code}, got {context.response.status_code}. Response: {context.response.text}"

@then('the response should contain the note title')
def step_check_title_in_response(context):
    data = context.response.json()
    assert 'title' in data
    if hasattr(context, 'created_title'):
        assert data['title'] == context.created_title

@then('the response body should be an empty list')
def step_check_empty_list(context):
    data = context.response.json()
    assert isinstance(data, list) and len(data) == 0

@then('the response should contain a list of notes')
def step_check_list_notes(context):
    data = context.response.json()
    assert isinstance(data, list) and len(data) > 0

@then('the response should contain the correct note title')
def step_check_correct_title(context):
    data = context.response.json()
    assert data.get('title') == context.created_title

@then('the response should contain the updated title')
def step_check_updated_title(context):
    data = context.response.json()
    assert data.get('title') == context.payload['title']

@then('the note should no longer exist')
def step_check_note_deleted(context):
    client = get_client(context)
    response = client.get_note_by_id(context.note_id)
    assert response.status_code == 404, "Note still exists after deletion"