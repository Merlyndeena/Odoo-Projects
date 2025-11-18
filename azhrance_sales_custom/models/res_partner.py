from odoo import models, fields, api


class ResPartner(models.Model):
    _inherit = 'res.partner'


    emirate = fields.Selection([
        ('dubai', 'Dubai'),
        ('abu_dhabi', 'Abu Dhabi'),
        ('sharjah', 'Sharjah'),
        ('ajman', 'Ajman'),
        ('ras_al_khaimah', 'Ras Al Khaimah'),
        ('fujairah', 'Fujairah'),
        ('umm_al_quwain', 'Umm Al Quwain'),
    ], string='Emirate')

    delivery_mode = fields.Selection([
        ('cod', 'COD'),
        ('paid', 'Paid'),
    ], string='Delivery Mode')



    mobile = fields.Char(string='Contact Number', required=True)

    _sql_constraints = [
        ('mobile_mandatory', 'CHECK(mobile IS NOT NULL)', 'Customer Contact Number is mandatory!'),
    ]

