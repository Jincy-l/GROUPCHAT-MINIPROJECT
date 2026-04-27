from django.apps import AppConfig


class AUsersConfig(AppConfig):
    default_auto_feild='django.db.models.BigAutoField'
    name = 'a_users'
    
    def ready(self):
        import  a_users.signals
