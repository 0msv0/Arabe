from django.core.management.base import BaseCommand

from service.services import services
from service.models import ServiceType


class Command(BaseCommand):
    help = 'Insert service types'

    def add_arguments(self, parser):
        pass

    def handle(self, *args, **options):
        self.stdout.write(self.style.MIGRATE_HEADING('inserting service types: '))
        added_services = ServiceType.objects.all()
        try:
            for service in services:
                try:
                    service_temp = added_services.filter(name=service.get('name'))
                    if len(service_temp) > 0:
                        self.stdout.write(self.style.ERROR('duplicated: ' + service.get('name')))
                        continue
                    ServiceType.objects.create(**service)
                    self.stdout.write(self.style.SUCCESS('successful insert: ' + service.get('name')))
                except:
                    self.stdout.write(self.style.ERROR('Error in insert: ' + service.get('name')))
                    pass
            self.stdout.write(self.style.SUCCESS('Done'))

        except Exception as e:
            print(e)
            self.stdout.write(self.style.ERROR('Could not insert services'))
