from django.shortcuts import get_object_or_404, render
from bookmark.models import Bookmark

def BookmarkLV(request):
	latest_bookmark_list = Bookmark.objects.all().order_by('-id')[:5]
	context = {'object_list': latest_bookmark_list}
	return render(request, 'bookmark/bookmark_list.html', context)

def BookmarkDV(request, bookmark_id):
	bookmark = get_object_or_404(Bookmark, pk=bookmark_id)
	return render(request, 'bookmark/bookmark_detail.html', {'object': bookmark})