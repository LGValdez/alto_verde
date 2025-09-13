from odoo import models, fields


class ResidentRegistry(models.Model):
    _name = "resident.registry"
    _description = "Resident Registry"

    apartment_id = fields.Many2one("apartment.registry", string="Apartment", required=True)
    resident_id = fields.Many2one("res.partner", string="Resident", required=True)
    ownership_relation = fields.Selection([
        ("owner", "Owner"),
        ("tenant", "Tenant"),
        ("family_member", "Family Member"),
        ("other", "Other"),
    ], string="Ownership Relation", required=True)
    is_inhabitant = fields.Boolean(string="Is Inhabitant", default=True)
