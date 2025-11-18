from odoo import models, fields
from odoo.exceptions import UserError

class SendPOWizard(models.TransientModel):
    _name = "send.po.wizard"
    _description = "Send Purchase Order Wizard"

    company_id = fields.Many2one('res.company', string='Company', required=True)
    po_date = fields.Date(string='PO Date', required=True)
    split_by_division = fields.Boolean(string='Split by Division')

    def _get_vendor(self):
        if self.company_id and self.company_id.partner_id:
            return self.company_id.partner_id.id

    def action_confirm(self):
        active_ids = self.env.context.get('active_ids', [])
        sale_orders = self.env['sale.order'].browse(active_ids)

        if not sale_orders:
            return

        vendor_id = self._get_vendor()
        PurchaseOrder = self.env['purchase.order']
        PurchaseOrderLine = self.env['purchase.order.line']
        SaleOrder = self.env['sale.order']

        def aggregate_lines(orders):
            all_lines = {}
            for order in orders:
                for line in order.order_line:
                    pid = line.product_id.id
                    if pid not in all_lines:
                        all_lines[pid] = {
                            'qty': 0.0,
                            'uom': line.product_uom.id,
                            'price_unit': line.price_unit
                        }
                    all_lines[pid]['qty'] += line.product_uom_qty
            return all_lines

        if self.split_by_division:
            divisions = {}
            for order in sale_orders:
                division = order.division_id
                if division not in divisions:
                    divisions[division] = []
                divisions[division].append(order)

            for division, orders in divisions.items():
                lines = aggregate_lines(orders)
                po_vals = {
                    'partner_id': vendor_id,
                    'company_id': self.env.company.id,
                    'date_order': self.po_date,
                    'origin': ', '.join(o.name for o in orders),
                    'division_id': division.id if division else False
                }
                po = PurchaseOrder.create(po_vals)

                for pid, vals in lines.items():
                    PurchaseOrderLine.create({
                        'order_id': po.id,
                        'product_id': pid,
                        'product_qty': vals['qty'],
                        'product_uom': vals['uom'],
                        'price_unit': vals['price_unit'],
                    })
        else:
            lines = aggregate_lines(sale_orders)
            po_vals = {
                'partner_id': vendor_id,
                'company_id': self.env.company.id,
                'date_order': self.po_date,
                'origin': ', '.join(o.name for o in sale_orders)
            }
            po = PurchaseOrder.create(po_vals)

            for pid, vals in lines.items():
                PurchaseOrderLine.create({
                    'order_id': po.id,
                    'product_id': pid,
                    'product_qty': vals['qty'],
                    'product_uom': vals['uom'],
                    'price_unit': vals['price_unit'],
                })

        if self.split_by_division:
            for division, orders in divisions.items():
                lines = aggregate_lines(orders)
                so_vals = {
                    'partner_id': sale_orders[0].company_id.partner_id.id,

                    'company_id': self.company_id.id,
                    'order_line': [],
                    'division_id': division.id if division else False,
                }
                for pid, vals in lines.items():
                    so_vals['order_line'].append((0, 0, {
                        'product_id': pid,
                        'product_uom_qty': vals['qty'],
                        'product_uom': vals['uom'],
                        'price_unit': vals['price_unit']
                    }))
                SaleOrder.with_company(self.company_id.id).create(so_vals)
        else:
            lines = aggregate_lines(sale_orders)
            so_vals = {
                'partner_id': sale_orders[0].company_id.partner_id.id,

                'company_id': self.company_id.id,
                'order_line': [],
            }
            for pid, vals in lines.items():
                so_vals['order_line'].append((0, 0, {
                    'product_id': pid,
                    'product_uom_qty': vals['qty'],
                    'product_uom': vals['uom'],
                    'price_unit': vals['price_unit']
                }))
            SaleOrder.with_company(self.company_id.id).create(so_vals)
