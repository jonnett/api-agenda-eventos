from rest_framework.pagination import PageNumberPagination


class PaginacionEventos(PageNumberPagination):
    """Sobre {count, next, previous, results}: 6 por página, ajustable con page_size hasta 50."""

    page_size = 6
    page_size_query_param = "page_size"
    max_page_size = 50
