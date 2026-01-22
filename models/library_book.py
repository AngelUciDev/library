from odoo import api, fields, models


class LibraryBook(models.Model):
    """Modelo base para gestionar libros.
    Incluye campos mínimos: título, autor y fecha de publicación.
    """

    _name = "library.book"
    _description = "Library Book"
    _rec_name = "name"
    _inherit = ["mail.thread", "mail.activity.mixin"]

    name = fields.Char(string="Title", required=True, tracking=True)
    author = fields.Char(string="Author", required=True, tracking=True)
    publication_date = fields.Date(string="Publication Date", required=True, tracking=True)

    # Campo técnico para referencia futura (no visible por defecto).
    active = fields.Boolean(default=True)
