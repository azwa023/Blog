from django.contrib import admin
from .models import Post

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    # 1. Kolom yang akan muncul di daftar tabel admin
    list_display = ('title', 'slug', 'author', 'created_at', 'updated_at')

    # 2. Membuat slug terisi otomatis saat kita mengetik judul (cukup tulis sekali)
    prepopulated_fields = {'slug': ('title',)}

    # 3. Menambahkan fitur pencarian berdasarkan judul dan isi berita
    search_fields = ('title', 'body')
    
    # 4. Tambahan: Menambahkan filter di samping kanan (sangat berguna!)
    list_filter = ('author', 'created_at')