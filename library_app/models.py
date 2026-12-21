from django.db import models
import uuid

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

    def display_books(self):
        return ', '.join(book.title for book in self.book_set.all())

    display_books.short_description = 'Books'

class Genre(models.Model):
    name = models.CharField(max_length=20, verbose_name="pavadinimas")

    def __str__(self):
        return f"{self.name}"

    class Meta:
        verbose_name = "Žanras"
        verbose_name_plural = "Žanrai"

class Book(models.Model):
    title = models.CharField(max_length=100)
    summary = models.TextField(max_length=1500, help_text="Trumpas knygos aprašymas")
    isbn = models.CharField(max_length=13)
    author = models.ForeignKey(to=Author, on_delete=models.SET_NULL, null=True, blank=True)
    genre = models.ManyToManyField(to=Genre)

    def __str__(self) -> str:
        return f"{self.title}: {self.author}"

    def display_genre(self):
        return ", ".join(elem.name for elem in self.genre.all())

    display_genre.short_description = "Genre"

class BookInstance(models.Model):
    """
    Fizinis knygos egzempliorius
    """
    uuid = models.UUIDField(default=uuid.uuid4)
    due_back = models.DateField(verbose_name="Bus prieinama", null=True, blank=True)
    book = models.ForeignKey(to=Book, on_delete=models.SET_NULL, null=True, blank=True)

    LOAN_STATUS = (
            ('a', 'Administruojama'),
            ('p', 'Paimta'),
            ('g', 'Galima paimti'),
            ('r', 'Rezervuota')
    )

    status = models.CharField(max_length=1, choices=LOAN_STATUS, default='a', blank=True)

    def __str__(self) -> str:
        return f"{self.uuid} {self.book}"
