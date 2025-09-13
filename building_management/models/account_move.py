from odoo import models, fields


class AccountMove(models.Model):
    _inherit = "account.move"

    apartment_id = fields.Many2one("apartment.registry", string="Apartment")
