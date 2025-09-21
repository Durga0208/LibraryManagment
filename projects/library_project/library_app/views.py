from django.shortcuts import render, redirect, get_object_or_404
from .models import Book, Member, BorrowRecord
from .forms import BookForm, MemberForm, BorrowForm

def home(request):
    return render(request, 'library_app/home.html')

# Books
def book_list(request):
    books = Book.objects.all()
    return render(request, 'library_app/book_list.html', {'books': books})

def book_add(request):
    # Handle both GET (show empty form) and POST (save data)
    if request.method == "POST":
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()               # <-- Saves to the database
            return redirect('book_list')
    else:
        form = BookForm()
    return render(request, 'library_app/book_form.html', {'form': form})

def book_edit(request, pk):
    book = get_object_or_404(Book, pk=pk)
    form = BookForm(request.POST or None, instance=book)
    if form.is_valid():
        form.save()
        return redirect('book_list')
    return render(request, 'library_app/book_form.html', {'form': form})

def book_delete(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        book.delete()
        return redirect('book_list')
    return render(request, 'library_app/book_confirm_delete.html', {'book': book})

# Similar views for Member
def member_list(request):
    members = Member.objects.all()
    return render(request, 'library_app/member_list.html', {'members': members})

def member_add(request):
    form = MemberForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('member_list')
    return render(request, 'library_app/member_form.html', {'form': form})

# Borrow records
def borrow_list(request):
    records = BorrowRecord.objects.select_related('member','book')
    return render(request, 'library_app/borrow_list.html', {'records': records})

def borrow_add(request):
    form = BorrowForm(request.POST or None)
    if form.is_valid():
        record = form.save(commit=False)
        if record.book.available_copies > 0:
            record.book.available_copies -= 1
            record.book.save()
            record.save()
            return redirect('borrow_list')
    return render(request, 'library_app/borrow_form.html', {'form': form})


# Create your views here.
