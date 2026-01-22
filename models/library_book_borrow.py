from odoo import api, models, _


class LibraryBookBorrow(models.Model):
    """Extensión del modelo para añadir acción de marcar como prestado.
    Esta primera extensión no agrega el campo 'estado'; solo habilita el botón.
    """

    _inherit = "library.book"

    def action_mark_borrowed(self):
        """Marca el libro como prestado de forma básica.
        En esta fase solo registra un mensaje en el chatter.
        La lógica completa de estados se añadirá en la siguiente extensión.
        """
        for book in self:
            book.message_post(body=_("The book was marked as borrowed."))
        return True
