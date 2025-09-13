from odoo import models, fields, api


class BuildingExpense(models.Model):
    _name = "building.expense"
    _description = "Building Expense"

    building_id = fields.Many2one("building.registry", string="Building", required=True)
    total_amount = fields.Float(string="Total Amount", compute="_compute_total_amount")
    description = fields.Text(string="Description")
    expense_line_ids = fields.One2many("building.expense.line", "expense_id", string="Expense Lines")

    @api.depends("expense_line_ids.amount")
    def _compute_total_amount(self):
        for detail in self:
            detail.total_amount = sum(line.amount for line in detail.expense_line_ids)


class BuildingExpenseLine(models.Model):
    _name = "building.expense.line"
    _description = "Building Expense Line"

    expense_id = fields.Many2one("building.expense", string="Expense", required=True)
    description = fields.Text(string="Description", required=True)
    amount = fields.Float(string="Amount", required=True)
