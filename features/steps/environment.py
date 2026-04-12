from pages.api_client import NotesApiClient

def before_all(context):
    context.client = NotesApiClient(base_url="http://127.0.0.1:5000")

def before_scenario(context, scenario):
    pass

def after_scenario(context, scenario):
    pass