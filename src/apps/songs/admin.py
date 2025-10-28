from django.contrib import admin
from django.http import HttpResponse
from django.template.loader import render_to_string
from django.utils.html import format_html
from django.conf import settings
from markdownx.admin import MarkdownxModelAdmin
import markdown
import io
# from xhtml2pdf import pisa
import pdfkit
from datetime import datetime

from .models import Song
from pathlib import Path

from apps.common.utils import convert_ttf_to_data_uri

pdfkit_config = pdfkit.configuration(wkhtmltopdf=settings.WKHTMLTOPDF_PATH)


@admin.register(Song)
class SongAdmin(MarkdownxModelAdmin):
    """Admin interface for Song model with markdown support"""

    list_display = [
        'title',
        'author',
        'created_at',
        'changed_at',
        'preview_text'
    ]
    list_filter = ['author', 'created_at', 'changed_at']
    search_fields = ['title', 'author', 'text']
    readonly_fields = ['created_at', 'changed_at']
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'author')
        }),
        ('Content', {
            'fields': ('text', 'additional_info'),
            'description': 'Use Markdown syntax for formatting lyrics and chords'
        }),
        ('Display Options', {
            'fields': ('font_size', 'monospace', 'font_name'),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'changed_at'),
            'classes': ('collapse',)
        }),
    )

    actions = ['export_songs_html', 'export_songs_pdf']

    def preview_text(self, obj):
        """Show preview of song text"""
        if obj.text:
            preview = obj.text[:100] + '...' if len(obj.text) > 100 else obj.text
            return format_html('<span title="{}">{}</span>', obj.text, preview)
        return "No text"
    preview_text.short_description = 'Text Preview'

    def export_songs_html(self, request, queryset):
        """Export selected songs as HTML"""
        songs_data = []
        for song in queryset:
            # Convert markdown to HTML
            md = markdown.Markdown(extensions=['extra'])
            html_text = md.convert(song.text)

            songs_data.append({
                'song': song,
                'html_text': html_text
            })

        # Render template
        html_content = render_to_string('songs_export_template.html', {
            'songs': songs_data,
            'export_date': datetime.now(),
            'total_songs': queryset.count()
        })

        # Create HTTP response
        response = HttpResponse(html_content, content_type='text/html')
        filename = f'songbook_{datetime.now().strftime("%Y%m%d_%H%M%S")}.html'
        response['Content-Disposition'] = f'attachment; filename="{filename}"'
        return response

    export_songs_html.short_description = "Export selected songs as HTML"

    def export_songs_pdf(self, request, queryset):
        """Export selected songs as PDF"""
        songs_data = []
        
        # we need to remove the drive on windows systems
        app_abs_path = Path(settings.BASE_DIR)
        rel_font_path = 'static/' + settings.PDF_DEFAULT_FONT_PATH
        font_path = Path(app_abs_path) / rel_font_path
        font_as_data_uri = convert_ttf_to_data_uri(font_path)
        for song in queryset:
            # Convert markdown to HTML
            md = markdown.Markdown(extensions=['extra'])
            html_text = md.convert(song.text)

            songs_data.append({
                'song': song,
                'html_text': html_text.strip()
            })

        # Render template for PDF
        html_content = render_to_string('songs_export_pdf.html', {
            'songs': songs_data,
            'export_date': datetime.now(),
            'total_songs': queryset.count(),
            'font_path': font_as_data_uri,
        })

        # Create PDF
        toc = {"xsl-style-sheet": str(app_abs_path / 'templates/includes/pdf_toc.xsl')}
        try:
            result = pdfkit.from_string(html_content, False, configuration=pdfkit_config, toc=toc)
        except Exception as e:
            return HttpResponse(f'Error generating PDF: {e}', status=500)
        if result:
            response = HttpResponse(result, content_type='application/pdf')
            filename = f'songbook_{datetime.now().strftime("%Y%m%d_%H%M%S")}.pdf'
            response['Content-Disposition'] = f'attachment; filename="{filename}"'
            return response
        else:
            return HttpResponse('Error generating PDF', status=500)

    export_songs_pdf.short_description = "Export selected songs as PDF"
