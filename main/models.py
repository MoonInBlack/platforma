from django.db import models
from django.utils.text import slugify
from django.urls import reverse


class PublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(is_published=Post.Status.PUBLISHED)


class Post(models.Model):
    class Status(models.IntegerChoices):
        DRAFT = 0, "Черновик"
        PUBLISHED = 1, "Опубликовано"

    title = models.CharField(max_length=255, verbose_name="Заголовок")
    slug = models.SlugField(
        max_length=255, unique=True, db_index=True, verbose_name="Slug"
    )
    photo = models.ImageField(
        upload_to="images/%Y/%m/%d/",
        default=None,
        blank=True,
        null=True,
        verbose_name="Фото",
    )
    content = models.TextField(blank=True, verbose_name="Текст")
    time_create = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    time_update = models.DateTimeField(
        auto_now=True, verbose_name="Дата редактирования"
    )
    is_published = models.BooleanField(
        choices=tuple(map(lambda x: (bool(x[0]), x[1]), Status.choices)),
        default=Status.DRAFT,
        verbose_name="Состояние",
    )
    cat = models.ForeignKey(
        "Category",
        on_delete=models.PROTECT,
        related_name="posts",
        verbose_name="Категория",
    )

    objects = models.Manager()
    published = PublishedManager()

    def save_slug(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save_slug(*args, **kwargs)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Публикации"
        verbose_name_plural = "Публикации"
        ordering = ["-time_create"]
        indexes = [models.Index(fields=["-time_create"])]

    def get_absolute_url(self):
        return reverse("post", kwargs={"post_slug": self.slug})


class Category(models.Model):
    name = models.CharField(max_length=100, db_index=True, verbose_name="Категория")
    slug = models.SlugField(max_length=250, unique=True, db_index=True)

    def save_slug(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save_slug(*args, **kwargs)

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("category", kwargs={"cat_slug": self.slug})



class PostImage(models.Model):
    post = models.ForeignKey(
        Post, on_delete=models.CASCADE, verbose_name="Фото"
    )
    photo = models.ImageField(upload_to="images/%Y/%m/%d/")
