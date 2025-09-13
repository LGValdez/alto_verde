from odoo import models, fields
import logging

_logger = logging.getLogger(__name__)


class ExpenseCollector(models.TransientModel):
    _name = "expense.collector"
    _description = "Expense Collector Wizard"

    building_id = fields.Many2one("building.registry", string="Building", required=True)

    def collect_expenses(self):
        total_square_meters = self.building_id.total_square_meters
        total_expenses = self.building_id.expense_ids[0].total_amount
        
        for apartment in self.building_id.apartment_ids:
            amount_to_pay = round((apartment.square_meters / total_square_meters) * total_expenses, 2)
            self._create_invoice_for_apartment(apartment, amount_to_pay)
    
    def _create_invoice_for_apartment(self, apartment, amount_to_pay):
        # Placeholder for invoice creation logic
        _logger.info(f"Creating invoice for Apartment {apartment.apartment_number} with amount {amount_to_pay}")
        self.env['account.move'].create({
            'move_type': 'out_invoice',
            'partner_id': apartment.owner_ids[0].id if apartment.owner_ids else None,
            'apartment_id': apartment.id,
            'invoice_line_ids': [(0, 0, {
                'name': f'Building Expense for {apartment.apartment_number}',
                'quantity': 1,
                'price_unit': amount_to_pay,
            })],
        })
