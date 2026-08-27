import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "OnlinePollVotingSystem.settings")

application = get_wsgi_application()