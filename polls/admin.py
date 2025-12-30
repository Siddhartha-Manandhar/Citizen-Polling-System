from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, Leader, Poll, PollOption, Vote, Comment


class CustomUserAdmin(BaseUserAdmin):
    list_display = ('username', 'email', 'name', 'province', 'city', 'is_admin', 'is_staff')
    list_filter = ('is_admin', 'is_staff', 'is_superuser', 'province')
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Personal info', {'fields': ('name', 'email', 'province', 'city')}),
        ('Permissions', {'fields': ('is_admin', 'is_staff', 'is_superuser', 'is_active', 'groups', 'user_permissions')}),
        ('Important dates', {'fields': ('last_login', 'date_joined')}),
    )
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'email', 'name', 'province', 'city', 'password1', 'password2', 'is_admin'),
        }),
    )
    search_fields = ('username', 'email', 'name')
    ordering = ('username',)


class PollOptionInline(admin.TabularInline):
    model = PollOption
    extra = 3


class PollAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at', 'is_active')
    list_filter = ('is_active', 'created_at')
    search_fields = ('title', 'description')
    inlines = [PollOptionInline]
    ordering = ('-created_at',)


class LeaderAdmin(admin.ModelAdmin):
    list_display = ('name', 'party', 'created_at')
    list_filter = ('party', 'created_at')
    search_fields = ('name', 'party')
    ordering = ('name',)


class VoteAdmin(admin.ModelAdmin):
    list_display = ('user', 'poll', 'option', 'voted_at')
    list_filter = ('poll', 'voted_at')
    search_fields = ('user__username', 'poll__title')
    ordering = ('-voted_at',)


class CommentAdmin(admin.ModelAdmin):
    list_display = ('user', 'poll', 'comment_text_preview', 'created_at')
    list_filter = ('poll', 'created_at')
    search_fields = ('user__username', 'poll__title', 'comment_text')
    ordering = ('-created_at',)
    
    def comment_text_preview(self, obj):
        return obj.comment_text[:50] + '...' if len(obj.comment_text) > 50 else obj.comment_text
    comment_text_preview.short_description = 'Comment'


admin.site.register(User, CustomUserAdmin)
admin.site.register(Leader, LeaderAdmin)
admin.site.register(Poll, PollAdmin)
admin.site.register(Vote, VoteAdmin)
admin.site.register(Comment, CommentAdmin)
