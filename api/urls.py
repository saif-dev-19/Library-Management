from rest_framework.routers import DefaultRouter
from books import views as BookViews
from django.urls import path,include
from borrow import views as BorrowViews


router = DefaultRouter()
router.register("books",BookViews.ViewBooks,basename="books")
router.register("categories",BookViews.ViewCategory)
router.register("authors",BookViews.ViewAuthor,basename="authors")
router.register("borrows-book",BorrowViews.BorrowBookView, basename="borrows-book")







urlpatterns = [
    path("",include(router.urls)),
]
