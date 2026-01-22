from odoo import api, fields, models, _
from odoo.exceptions import ValidationError


class LibraryBookState(models.Model):
    """Extensión del modelo para añadir estado, préstamo y validaciones."""

    _inherit = "library.book"

    state = fields.Selection(
        [
            ("available", "Available"),
            ("borrowed", "Borrowed"),
            ("reserved", "Reserved"),
        ],
        string="Status",
        default="available",
        tracking=True,
        required=True,
    )
    borrower_id = fields.Many2one("res.partner", string="Borrowed By", tracking=True)
    borrow_date = fields.Datetime(string="Borrow Date", tracking=True)
    library_id = fields.Many2one(
        "res.company",
        string="Library (Company)",
        default=lambda self: self.env.company.id,
        tracking=True,
    )

    def action_borrow(self):
        """Acción para marcar como 'borrowed' con validaciones."""
        for book in self:
            if book.state != "available":
                raise ValidationError(
                    _("Only books in status 'available' can be borrowed.")
                )
            if not book.borrower_id:
                raise ValidationError(_("Select who the book is borrowed by."))
            # Actualiza datos de préstamo
            book.write(
                {
                    "state": "borrowed",
                    "borrow_date": fields.Datetime.now(),
                    "library_id": self.env.company.id,
                }
            )
        return True

    def action_reserve(self):
        """Acción para marcar como 'reserved'."""
        for book in self:
            if book.state != "available":
                raise ValidationError(
                    _("Only books in status 'available' can be reserved.")
                )
            book.write({"state": "reserved"})
        return True

    def action_set_available(self):
        """Acción para devolver o liberar el libro."""
        for book in self:
            if book.state not in ("borrowed", "reserved"):
                raise ValidationError(
                    _("The book is already available; no changes to apply.")
                )
            book.write(
                {"state": "available", "borrower_id": False, "borrow_date": False}
            )
        return True
