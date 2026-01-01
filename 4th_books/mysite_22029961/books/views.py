from django.shortcuts import get_object_or_404, render
from books.models import Book

# 도서 목록 보기
def book_list(request):
    books = Book.objects.all()  # 모든 도서를 가져옴
    contexts = {'books': books}
    return render(request, 'books/book_list.html', contexts)

# 도서 상세 보기
def book_detail(request, id):
    book = get_object_or_404(Book, pk=id)
    context = {'book': book}
    return render(request, 'books/book_detail.html', context)