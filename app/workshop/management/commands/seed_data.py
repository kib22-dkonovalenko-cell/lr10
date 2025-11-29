from django.core.management.base import BaseCommand
from workshop.models import Client, Car, Repair
from datetime import date

class Command(BaseCommand):
    help = 'Заповнює базу даних даними з ЛР (SQL script converted)'

    def handle(self, *args, **kwargs):
        # 1. Очищення старих даних (TRUNCATE ... CASCADE аналог)
        self.stdout.write('Очищення бази даних...')
        Repair.objects.all().delete()
        Car.objects.all().delete()
        Client.objects.all().delete()

        # 2. Додавання КЛІЄНТІВ
        # Ми явно вказуємо id, щоб зберегти зв'язки з вашого скрипта
        self.stdout.write('Додавання клієнтів...')
        clients = [
            Client(id=1, company_name='Alpha Corp', account_num='UA1001', phone='(044) 111-22-33', contact_person='Ivanenko I.', address='Kyiv, Shevchenka 1'),
            Client(id=2, company_name='Beta Ltd', account_num='UA1002', phone='(044) 222-33-44', contact_person='Petrenko P.', address='Lviv, Franka 10'),
            Client(id=3, company_name='Gamma Inc', account_num='UA1003', phone='(044) 333-44-55', contact_person='Sydorenko S.', address='Odesa, Deribasivska 5'),
            Client(id=4, company_name='Delta LLC', account_num='UA1004', phone='(044) 444-55-66', contact_person='Kovalenko K.', address='Kharkiv, Sumska 12'),
            Client(id=5, company_name='Epsilon Group', account_num='UA1005', phone='(044) 555-66-77', contact_person='Melnyk M.', address='Dnipro, Yavornytskogo 20'),
            Client(id=6, company_name='Zeta Individual', account_num='UA1006', phone='(050) 666-77-88', contact_person='Bondar B.', address='Kyiv, Lesi Ukrainky 5'),
        ]
        Client.objects.bulk_create(clients)

        # 3. Додавання АВТОМОБІЛІВ
        self.stdout.write('Додавання авто...')
        cars = [
            Car(id=1, model='focus', new_price=25000, client_id=1),
            Car(id=2, model='fiesta', new_price=18000, client_id=1),
            Car(id=3, model='mondeo', new_price=35000, client_id=2),
            Car(id=4, model='fusion', new_price=22000, client_id=3),
            Car(id=5, model='focus', new_price=26000, client_id=4),
            Car(id=6, model='mondeo', new_price=36000, client_id=5),
            Car(id=7, model='fiesta', new_price=17500, client_id=6),
            Car(id=8, model='fusion', new_price=21000, client_id=2),
        ]
        Car.objects.bulk_create(cars)

        # 4. Додавання РЕМОНТІВ
        self.stdout.write('Додавання ремонтів...')
        repairs = [
            Repair(start_date=date(2023, 1, 10), car_id=1, repair_type='planned', hourly_rate=500, discount=0, hours_needed=5),
            Repair(start_date=date(2023, 1, 12), car_id=2, repair_type='warranty', hourly_rate=0, discount=0, hours_needed=2),
            Repair(start_date=date(2023, 2, 1), car_id=3, repair_type='overhaul', hourly_rate=800, discount=5, hours_needed=20),
            Repair(start_date=date(2023, 2, 15), car_id=4, repair_type='planned', hourly_rate=500, discount=2, hours_needed=4),
            Repair(start_date=date(2023, 3, 5), car_id=1, repair_type='overhaul', hourly_rate=750, discount=10, hours_needed=15),
            Repair(start_date=date(2023, 3, 10), car_id=5, repair_type='warranty', hourly_rate=0, discount=0, hours_needed=3),
            Repair(start_date=date(2023, 3, 12), car_id=6, repair_type='planned', hourly_rate=600, discount=0, hours_needed=6),
            Repair(start_date=date(2023, 4, 1), car_id=7, repair_type='planned', hourly_rate=450, discount=5, hours_needed=4),
            Repair(start_date=date(2023, 4, 5), car_id=8, repair_type='warranty', hourly_rate=0, discount=0, hours_needed=2),
            Repair(start_date=date(2023, 4, 20), car_id=2, repair_type='planned', hourly_rate=500, discount=0, hours_needed=3),
            Repair(start_date=date(2023, 5, 1), car_id=3, repair_type='warranty', hourly_rate=0, discount=0, hours_needed=5),
            Repair(start_date=date(2023, 5, 10), car_id=4, repair_type='overhaul', hourly_rate=800, discount=7, hours_needed=25),
            Repair(start_date=date(2023, 6, 1), car_id=5, repair_type='planned', hourly_rate=550, discount=3, hours_needed=4),
            Repair(start_date=date(2023, 6, 15), car_id=6, repair_type='overhaul', hourly_rate=900, discount=10, hours_needed=30),
            Repair(start_date=date(2023, 6, 20), car_id=7, repair_type='warranty', hourly_rate=0, discount=0, hours_needed=1),
        ]
        Repair.objects.bulk_create(repairs)

        self.stdout.write(self.style.SUCCESS('Дані успішно додано!'))