from django.shortcuts import render, redirect

books = []
next_id = 1


def book_list(request):
    return render(request, "book_list.html", {"books": books})


def create_book(request):
    global next_id

    if request.method == "POST":
        books.append({
            "id": next_id,
            "title": request.POST["title"],
            "author": request.POST["author"]
        })
        next_id += 1
        return redirect("book_list")

    return render(request, "book_form.html")


def book_detail(request, book_id):
    book = next((b for b in books if b["id"] == book_id), None)

    return render(request, "book_detail.html", {"book": book})


def edit_book(request, book_id):
    book = next((b for b in books if b["id"] == book_id), None)

    if not book:
        return redirect("book_list")

    if request.method == "POST":
        book["title"] = request.POST["title"]
        book["author"] = request.POST["author"]
        return redirect("book_list")

    return render(request, "book_form.html", {"book": book})


def delete_book(request, book_id):
    global books

    books = [b for b in books if b["id"] != book_id]

    return redirect("book_list")