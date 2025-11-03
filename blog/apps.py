from django.apps import AppConfig


class BlogConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'blog'

    def ready(self):
        import blog.models  # This will register the user profile signals
        import blog.signals  # This will register the newsletter signals
