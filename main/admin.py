from django.contrib import admin, messages
from django.utils.safestring import mark_safe

from .models import Post, Category


'''
   Добавление полей, сортировка, ссылки, кол-во постов на 
   странице, пункты в меню действий в админ панели,
   поиск по title и Category('cat__name')
'''



@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    fields = ['title', 'slug', 'content', 'photo', 'post_photo', 'cat']  # отображение полей для редактирования постов
    readonly_fields = ['post_photo']
    prepopulated_fields = {'slug': ('title',)}  # автоматическое формирование slug в посте
    list_display = ('title', 'post_photo', 'time_create', 'is_published', 'cat')
    list_display_links = ('title',)
    ordering = ['-time_create', 'title']
    list_editable = ('is_published',)
    list_per_page = 5
    actions = ['set_published', 'set_draft',]
    search_fields = ['title', 'cat__name']
    list_filter = ['cat__name', 'is_published']
    save_on_top = True

    @admin.display(description='Изображение', ordering='content')
    def post_photo(self, post: Post):
        if post.photo:
            return mark_safe(f"<img src='{post.photo.url}' width=50 height=50>")
        return 'Без фото'

    @admin.action(description='Опубликовать выбранные записи')
    def set_published(self, request, queryset):
        count = queryset.update(is_published=Post.Status.PUBLISHED)
        self.message_user(request, f"Изменено {count}")

    @admin.action(description='Снять с публикации выбранные записи')
    def set_draft(self, request, queryset):
        count = queryset.update(is_published=Post.Status.DRAFT)
        self.message_user(request, f"{count} снято с публикации", messages.WARNING)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    list_display_links = ('id', 'name')
    prepopulated_fields = {'slug': ('name',)}











