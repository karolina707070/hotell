from django.db import models


class Document(models.Model):

    #Модель для хранения информации о документах

    series = models.CharField(max_length=20)
    number = models.CharField(max_length=50)
    issue_date = models.DateField()
    by = models.CharField(max_length=255)


class Guest(models.Model):

    #Модель для хранения информации о гостях.Связана с документом.

    full_name = models.CharField(max_length=255)
    phone_number = models.CharField(max_length=20)
    year = models.DateField()
    document = models.ForeignKey(Document,on_delete=models.CASCADE,related_name="guests")
    discount = models.DecimalField(max_digits=5, decimal_places=2)


class Category(models.Model):

    #Модель для категорий номеров отеля.

    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=True)


class Room(models.Model):

    #Модель для номеров отеля.Связана с категорией через внешний ключ.

    floor = models.IntegerField()
    room_count = models.IntegerField()
    bed_count = models.IntegerField()
    category = models.ForeignKey(Category,on_delete=models.CASCADE,related_name="rooms")


class Item(models.Model):

    #Модель для предметов номеров

    name = models.CharField(max_length=100)


class Equipment(models.Model):

    #Модель для связи категорий номеров с предметами оснащения.
    category = models.ForeignKey(Category, on_delete=models.CASCADE,related_name="equipment")
    item = models.ForeignKey( Item, on_delete=models.CASCADE, related_name="categories")


class Service(models.Model):

    #Модель для дополнительных услуг отеля

    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=True)


class Booking(models.Model):

    #Модель бронирования номера.Связывает гостя с номером.
    guest = models.ForeignKey(Guest,on_delete=models.CASCADE,related_name="bookings" )
    room = models.ForeignKey(Room,on_delete=models.CASCADE,related_name="bookings")
    check_in_date = models.DateField()
    check_out_date = models.DateField()
    total_cost = models.DecimalField(max_digits=10, decimal_places=2)
    is_paid = models.BooleanField()


class ServiceProvision(models.Model):

    #Модель для учета оказанных дополнительных услуг в рамках бронирования. Связывает бронирование с услугой, указывает количество и дату оказания.
    booking = models.ForeignKey( Booking, on_delete=models.CASCADE,related_name="services")
    service = models.ForeignKey(Service,on_delete=models.CASCADE,related_name="provisions")
    quantity = models.IntegerField()
    service_date = models.DateField()
