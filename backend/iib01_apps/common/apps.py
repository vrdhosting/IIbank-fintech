from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _


class CommonConfig(AppConfig):
    name = "iib01_apps.common"
    verbose_name = _("Common")
    default_auto_field = 'django.db.models.BigAutoField'
