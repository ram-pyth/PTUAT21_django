from django.contrib import admin
from .models import Author, Genre, Book, BookInstance

class BooksInstanceInline(admin.TabularInline):
    model = BookInstance
    extra = 0
    readonly_fields = ["uuid"]
    can_delete = False
    fields = ["uuid", "due_back", "status"]

class BookAdmin(admin.ModelAdmin):
    list_display = ["title", "isbn", "author", "display_genre"]
    inlines = [BooksInstanceInline]

class BookInstanceAdmin(admin.ModelAdmin):
    list_display = ["book", "due_back", "status"]
    list_filter = ["status", "due_back"]
    search_fields = ["uuid", "book__title"]
    list_editable = ["due_back", "status"]

    fieldsets = [
        ("Pagrindinis", {'fields': ("uuid", "book")}),
        ("Prieinamumas", {'fields': ("status", "due_back")})
    ]

class AuthorAdmin(admin.ModelAdmin):
    list_display = ["last_name", "first_name", "display_books"]

# Register your models here.
admin.site.register(Author, AuthorAdmin)
admin.site.register(Genre)
admin.site.register(Book, BookAdmin)
admin.site.register(BookInstance, BookInstanceAdmin)
