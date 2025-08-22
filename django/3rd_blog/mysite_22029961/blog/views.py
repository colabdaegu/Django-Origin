from django.views.generic import ListView, DetailView, ArchiveIndexView, YearArchiveView, MonthArchiveView, DayArchiveView, TodayArchiveView
from .models import Blog

class PostLV(ListView):
    model = Blog
    template_name = 'blog/post_all.html'
    context_object_name = 'posts'
    paginate_by = 2

class PostDV(DetailView):
    model = Blog
    template_name = 'blog/post_detail.html'
    context_object_name = 'post'

class PostAV(ArchiveIndexView):
    model = Blog
    date_field = 'create_dt'
    template_name = 'blog/post_archive.html'

class PostYAV(YearArchiveView):
    model = Blog
    date_field = 'create_dt'
    make_object_list = True
    template_name = 'blog/post_archive_year.html'

class PostMAV(MonthArchiveView):
    model = Blog
    date_field = 'create_dt'
    template_name = 'blog/post_archive_month.html'

class PostDAV(DayArchiveView):
    model = Blog
    date_field = 'create_dt'
    template_name = 'blog/post_archive_day.html'

class PostTAV(TodayArchiveView):
    model = Blog
    date_field = 'create_dt'
    template_name = 'blog/post_archive_day.html'