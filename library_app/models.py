from django.db import models

# Create your models here.

# Kiekviena Django modelio klasė aprašo duomenų bazės lentelę.
# Iš klasės pavadinimo(lowercase) Django sudaro lentelės pavadinimą.
# Klasės atributai tampa lentelės stulpeliais, Field tipas
# (CharField, IntegerField ir kt.) nurodo duomenų tipą.
# id stulpelis(Integer tipo) kuriamas automatiškai, jeigu jis nenurodytas.
#
# Django pagal modelius ir migracijas sukuria bei atnaujina
# atitinkamą duomenų bazės lentelės struktūrą.

class Author(models.Model):
    # max_length – maksimalus simbolių skaičius.
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)

    # Nurodome, kaip modelio objektas bus atvaizduojamas kaip tekstas.
    def __str__(self):
        return f"{self.last_name}, {self.first_name}"
