from pathlib import Path
BASE_DIR=Path(__file__).resolve().parent.parent
SECRET_KEY='local-demo-only-change-in-production'
DEBUG=True
ALLOWED_HOSTS=['localhost','127.0.0.1']
ROOT_URLCONF='factorypilot.urls'
INSTALLED_APPS=['django.contrib.contenttypes','simulador']
MIDDLEWARE=['django.middleware.common.CommonMiddleware','django.middleware.csrf.CsrfViewMiddleware']
DATABASES={'default':{'ENGINE':'django.db.backends.sqlite3','NAME':BASE_DIR/'db.sqlite3'}}
TEMPLATES=[{'BACKEND':'django.template.backends.django.DjangoTemplates','DIRS':[BASE_DIR/'templates'],'APP_DIRS':True}]
DEFAULT_AUTO_FIELD='django.db.models.AutoField'
