from django.db import models
from django.utils import timezone
from markdownx.models import MarkdownxField


class Song(models.Model):
    """Model representing a song in the songbook"""
    
    title = models.CharField(max_length=200, help_text="Song title")
    author = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        help_text="Song author/composer (optional)"
    )
    text = MarkdownxField(
        help_text="Song lyrics and chords in Markdown format"
    )
    font_size = models.CharField(
        max_length=10,
        null=True,
        blank=True,
        help_text="Font size for rendering"
    )
    font_name = models.CharField(
        max_length=50,
        blank=True,
        null=True,
        help_text="Font family name (optional)"
    )
    monospace = models.BooleanField(
        default=False,
        help_text="Use monospace font for rendering (overrides font_name if set)"
    )
    additional_info = models.TextField(
        blank=True,
        null=True,
        help_text="Additional information (key, capo position, etc.) - displayed between title and text"
    )
    created_at = models.DateTimeField(
        default=timezone.now,
        help_text="Date and time when song was created"
    )
    changed_at = models.DateTimeField(
        auto_now=True,
        help_text="Date and time when song was last modified"
    )

    class Meta:
        ordering = ['title']
        verbose_name = 'Song'
        verbose_name_plural = 'Songs'

    def __str__(self):
        if self.author:
            return f"{self.title} - {self.author}"
        return self.title

    def get_display_info(self):
        """Get formatted additional info for display"""
        if self.additional_info:
            return self.additional_info.strip()
        return ""
