from odoo import models, fields, api


class BuildingRegistry(models.Model):
    _name = "building.registry"
    _description = "Building Registry"

    name = fields.Char(string="Building Name", required=True)
    total_square_meters = fields.Float(
        string="Total Square Meters",
        compute="_compute_total_square_meters",
    )

    apartment_ids = fields.One2many("apartment.registry", "building_id", string="Apartments")
    expense_ids = fields.One2many("building.expense", "building_id", string="Expenses")

    @api.depends("apartment_ids.square_meters")
    def _compute_total_square_meters(self):
        for building in self:
            building.total_square_meters = sum(
                apartment.square_meters for apartment in building.apartment_ids
            )

    def action_open_expense_collector(self):
        self.ensure_one()
        return {
            "name": "Expense Collector",
            "type": "ir.actions.act_window",
            "res_model": "expense.collector",
            "view_mode": "form",
            "context": {"default_building_id": self.id},
            "target": "new",
        }
