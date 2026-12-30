from django.conf import settings
from django.contrib.auth.decorators import login_required
from ninja import NinjaAPI
from ninja.security import HttpBearer


class GlobalAuth(HttpBearer):
    def authenticate(self, request, token):
        if token == 'supersecret':
            return token


if settings.DEBUG:
    api_title = 'Pharma DBMS dev API'
else:
    api_title = 'Pharma DBMS API'


api = NinjaAPI(
    title=api_title,
    version='1.0.0',
    auth=GlobalAuth(),
    docs_decorator=login_required,
)

api.add_router('projects/', 'chem.api.router')
