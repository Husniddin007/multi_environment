import os

environment = os.getenv('ENVIRONMENT', 'local')
print(f'ENVIRONMENT: {environment}')

if environment in ['local', 'testing']:
    from .testing import *
else:
    from .live import *