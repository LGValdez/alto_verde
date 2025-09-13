from odoo import models, fields, api


class ApartmentRegistry(models.Model):
    _name = "apartment.registry"
    _description = "Apartment Registry"
    _rec_name = "apartment_number"

    building_id = fields.Many2one("building.registry", string="Building", required=True)
    apartment_number = fields.Char(string="Apartment Number", required=True)
    square_meters = fields.Float(string="Square Meters")

    owner_ids = fields.Many2many(
        "res.partner",
        string="Owners",
        compute="_compute_residency",
    )
    inhabitant_ids = fields.Many2many(
        "res.partner",
        string="Inhabitants",
        compute="_compute_residency",
    )

    invoice_ids = fields.One2many("account.move", "apartment_id", string="Invoices")

    resident_registry_ids = fields.One2many("resident.registry", "apartment_id", string="Residents")

    @api.depends("resident_registry_ids.ownership_relation", "resident_registry_ids.is_inhabitant")
    def _compute_residency(self):
        for apartment in self:
            apartment.owner_ids = [
                rr.resident_id.id for rr in
                filter(lambda r: r.ownership_relation == "owner", apartment.resident_registry_ids)
            ]
            apartment.inhabitant_ids = [
                rr.resident_id.id for rr in
                filter(lambda r: r.is_inhabitant, apartment.resident_registry_ids)
            ]
