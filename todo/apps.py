from django.apps import AppConfig


class TodoConfig(AppConfig):
    name = 'todo'
    
    def ready(self):
        import todo.signals  # Import the signals module to register signal handlers
