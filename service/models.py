from django.db import models

class Client(models.Model):
    client_id = models.AutoField(primary_key=True)
    company_name = models.CharField(max_length=100, verbose_name="Компанія")
    account_num = models.CharField(max_length=50, blank=True)
    phone = models.CharField(max_length=20)
    contact_person = models.CharField(max_length=100, blank=True)
    address = models.TextField(blank=True)

    class Meta:
        db_table = 'clients' # Підключаємось до існуючої таблиці
        verbose_name = "Клієнт"
        verbose_name_plural = "Клієнти"

    def __str__(self):
        return self.company_name

class Car(models.Model):
    car_id = models.AutoField(primary_key=True)
    model = models.CharField(max_length=50)
    new_price = models.DecimalField(max_digits=10, decimal_places=2, null=True)
    client = models.ForeignKey(Client, on_delete=models.CASCADE, verbose_name="Власник")

    class Meta:
        db_table = 'cars'
        verbose_name = "Автомобіль"
        verbose_name_plural = "Автомобілі"

    def __str__(self):
        return f"Ford {self.model} ({self.client.company_name})"

class Repair(models.Model):
    repair_id = models.AutoField(primary_key=True)
    start_date = models.DateField(verbose_name="Дата ремонту")
    car = models.ForeignKey(Car, on_delete=models.CASCADE, verbose_name="Автомобіль")
    repair_type = models.CharField(max_length=50, verbose_name="Тип")
    hourly_rate = models.DecimalField(max_digits=10, decimal_places=2)
    discount = models.IntegerField(default=0)
    hours_needed = models.IntegerField(verbose_name="Години")

    class Meta:
        db_table = 'repairs'
        verbose_name = "Ремонт"
        verbose_name_plural = "Ремонти"

    def __str__(self):
        return f"{self.repair_type} - {self.car}"