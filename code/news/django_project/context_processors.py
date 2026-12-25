"""Site language: English or Ukrainian.

Each article carries both texts (``body`` and ``body_uk``). The templates
read ``lang`` to decide which one to show, and ``ui`` for the interface
strings. The choice arrives as ``?lang=uk`` and is kept in the session.

The interface strings live in the ``UI`` dict below rather than in gettext
catalogues, so there is nothing to compile. Django's own locale data is
activated too, which is what gives the date filters Ukrainian month names.
"""

from django.utils import translation

UI = {
    "en": {
        "flag_line": "Building in public",
        "strap": (
            "Notes from working through “Django for Beginners” by "
            "William S. Vincent — one chapter at a time, in public."
        ),
        "front_page": "Front page",
        "about": "About",
        "new_article": "New article",
        "log_in": "Log in",
        "sign_up": "Sign up",
        "log_out": "Log out",
        "by": "by",
        "continue_reading": "Continue reading",
        "letters": "Letters",
        "letters_title": "Letters to the Editor",
        "no_letters": "No letters on this one yet.",
        "write_letter": "Write a letter",
        "send": "Send",
        "or": "or",
        "to_leave_a_letter": "to leave a letter.",
        "back_to_front": "Back to the front page",
        "edit": "Edit",
        "delete": "Delete",
        "no_articles": "No articles yet",
        "no_articles_lead": "The presses are warm but the page is empty.",
        "colophon": "Built with Django while reading the book",
        "only_en": "This one has not been written in Ukrainian yet.",
    },
    "uk": {
        "flag_line": "Будую відкрито",
        "strap": (
            "Нотатки з книжки “Django for Beginners” Вільяма Вінсента "
            "— по розділу за раз, відкрито."
        ),
        "front_page": "Головна",
        "about": "Про газету",
        "new_article": "Нова стаття",
        "log_in": "Увійти",
        "sign_up": "Реєстрація",
        "log_out": "Вийти",
        "by": "автор:",
        "continue_reading": "Читати далі",
        "letters": "Листів",
        "letters_title": "Листи до редакції",
        "no_letters": "Листів ще немає.",
        "write_letter": "Написати листа",
        "send": "Надіслати",
        "or": "або",
        "to_leave_a_letter": "— щоб залишити листа.",
        "back_to_front": "На головну",
        "edit": "Редагувати",
        "delete": "Видалити",
        "no_articles": "Статей ще немає",
        "no_articles_lead": "Верстат готовий, але сторінка порожня.",
        "colophon": "Зроблено на Django під час читання книжки",
        "only_en": "Цю статтю українською ще не писали.",
    },
}

LANGUAGES = tuple(UI)
DEFAULT_LANGUAGE = "en"
SESSION_KEY = "site_lang"


def language(request):
    chosen = request.GET.get("lang")
    if chosen in LANGUAGES:
        request.session[SESSION_KEY] = chosen

    lang = request.session.get(SESSION_KEY, DEFAULT_LANGUAGE)
    if lang not in LANGUAGES:
        lang = DEFAULT_LANGUAGE

    translation.activate(lang)

    return {"lang": lang, "ui": UI[lang]}
