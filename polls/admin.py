from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, Leader, Poll, PollOption, Vote, Comment, Reaction, LeaderVote, LeaderReview, News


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


class ReactionAdmin(admin.ModelAdmin):
    list_display = ('user', 'poll', 'reaction_type', 'created_at')
    list_filter = ('reaction_type', 'created_at', 'poll')
    search_fields = ('user__username', 'poll__title')
    ordering = ('-created_at',)


class LeaderVoteAdmin(admin.ModelAdmin):
    list_display = ('user', 'leader', 'vote_type', 'created_at')
    list_filter = ('vote_type', 'created_at', 'leader')
    search_fields = ('user__username', 'leader__name')
    ordering = ('-created_at',)


class LeaderReviewAdmin(admin.ModelAdmin):
    list_display = ('user', 'leader', 'review_text_preview', 'created_at')
    list_filter = ('leader', 'created_at')
    search_fields = ('user__username', 'leader__name', 'review_text')
    ordering = ('-created_at',)
    
    def review_text_preview(self, obj):
        return obj.review_text[:50] + '...' if len(obj.review_text) > 50 else obj.review_text
    review_text_preview.short_description = 'Review'


class NewsAdmin(admin.ModelAdmin):
    list_display = ('title', 'source', 'posted_by', 'is_featured', 'created_at')
    list_filter = ('is_featured', 'created_at', 'source')
    search_fields = ('title', 'content', 'source')
    ordering = ('-created_at',)
    
    def save_model(self, request, obj, form, change):
        if not change:  # If creating new object
            obj.posted_by = request.user
        super().save_model(request, obj, form, change)


admin.site.register(User, CustomUserAdmin)
admin.site.register(Leader, LeaderAdmin)
admin.site.register(Poll, PollAdmin)
admin.site.register(Vote, VoteAdmin)
admin.site.register(Comment, CommentAdmin)
admin.site.register(Reaction, ReactionAdmin)
admin.site.register(LeaderVote, LeaderVoteAdmin)
admin.site.register(LeaderReview, LeaderReviewAdmin)
admin.site.register(News, NewsAdmin)
