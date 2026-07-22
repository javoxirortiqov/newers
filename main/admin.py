from django.contrib import admin
from .models import (
    Article,
    Tag,
    Category,
    Comment,
    Contex,
    NewsLetter,
    Contact
)


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "published",
        "views",
        "read_time",
        "date",
        "created_at",
    )
    list_filter = (
        "published",
        "date",
        "created_at",
        "categories",
        "tags",
    )
    search_fields = (
        "title",
        "intro",
    )
    list_editable = ("published",)
    filter_horizontal = (
        "tags",
        "categories",
    )
    readonly_fields = (
        "views",
        "date",
        "created_at",
    )
    date_hierarchy = "created_at"


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "name",
    )
    search_fields = ("name",)
    ordering = ("name",)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "name",
    )
    search_fields = ("name",)
    ordering = ("name",)


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = (
        "full_name",
        "email",
        "published",
        "created_at",
    )
    list_filter = (
        "published",
        "created_at",
    )
    search_fields = (
        "full_name",
        "email",
        "message",
    )
    list_editable = ("published",)
    readonly_fields = ("created_at",)
    date_hierarchy = "created_at"


@admin.register(Contex)
class ContexAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "article_id",
        "short_text",
    )
    search_fields = (
        "text",
        "article_id__title",
    )

    @admin.display(description="Text")
    def short_text(self, obj):
        return obj.text[:50] + "..." if len(obj.text) > 50 else obj.text


@admin.register(NewsLetter)
class NewsLetterAdmin(admin.ModelAdmin):
    list_display = (
        "email",
        "created_at",
    )
    search_fields = ("email",)
    readonly_fields = ("created_at",)
    date_hierarchy = "created_at"


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = (
        "full_name",
        "email",
        "phone_number",
        "subject",
        "created_at",
    )
    search_fields = (
        "full_name",
        "email",
        "phone_number",
        "subject",
        "text",
    )
    readonly_fields = ("created_at",)
    date_hierarchy = "created_at"