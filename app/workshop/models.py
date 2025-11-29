from django.db import models

class Client(models.Model):
    company_name = models.CharField(max_length=100, verbose_name="Назва компанії")
    account_num = models.CharField(max_length=50, verbose_name="Рахунок", null=True, blank=True)
    phone = models.CharField(max_length=20, verbose_name="Телефон")
    contact_person = models.CharField(max_length=100, verbose_name="Контактна особа", null=True, blank=True)
    address = models.TextField(verbose_name="Адреса", null=True, blank=True)

    def __str__(self):
        return self.company_name

    class Meta:
        verbose_name = "Клієнт"
        verbose_name_plural = "Клієнти"

class Car(models.Model):
    CAR_MODELS = [
        ('fiesta', 'Fiesta'),
        ('focus', 'Focus'),
        ('fusion', 'Fusion'),
        ('mondeo', 'Mondeo'),
    ]
    model = models.CharField(max_length=50, choices=CAR_MODELS, verbose_name="Марка авто")
    new_price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Вартість нової", null=True, blank=True)
    client = models.ForeignKey(Client, on_delete=models.CASCADE, verbose_name="Власник")

    def __str__(self):
        return f"{self.model} ({self.client})"

    class Meta:
        verbose_name = "Автомобіль"
        verbose_name_plural = "Автомобілі"

class Repair(models.Model):
    REPAIR_TYPES = [
        ('warranty', 'Гарантійний'),
        ('planned', 'Плановий'),
        ('overhaul', 'Капітальний'),
    ]
    start_date = models.DateField(verbose_name="Дата початку")
    car = models.ForeignKey(Car, on_delete=models.CASCADE, verbose_name="Автомобіль")
    repair_type = models.CharField(max_length=50, choices=REPAIR_TYPES, verbose_name="Тип ремонту")
    hourly_rate = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Вартість години")
    discount = models.IntegerField(verbose_name="Знижка (%)", default=0)
    hours_needed = models.IntegerField(verbose_name="Годин на ремонт")

    class Meta:
        verbose_name = "Ремонт"
        verbose_name_plural = "Ремонти"