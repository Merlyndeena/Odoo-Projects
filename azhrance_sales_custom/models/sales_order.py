from odoo import models, fields, api
from odoo.exceptions import ValidationError


class SaleOrder(models.Model):
    _inherit = 'sale.order'


    team_id = fields.Many2one(
        'crm.team',
        string='Sales Team',
        required=True,
        ondelete='restrict'
    )

    @api.model
    def default_get(self, fields_list):
        defaults = super().default_get(fields_list)
        defaults['team_id'] = False
        return defaults

    @api.onchange('partner_id')
    def _onchange_partner_id_remove_team(self):
        self.team_id = False


    partner_mobile = fields.Char(
        string='Contact No.',
        related='partner_id.mobile',
        readonly=False,
        required=True
    )

    partner_city = fields.Char(
        string='City',
        related='partner_id.city',
        readonly=False
    )

    partner_country = fields.Many2one(
        'res.country',
        string='Country',
        related='partner_id.country_id',
        readonly=False,
        required=True
    )

    partner_emirate = fields.Selection(
        string='Emirate',
        related='partner_id.emirate',
        readonly=False
    )

    partner_street = fields.Char(
        string='Address',
        related='partner_id.street',
        readonly=False
    )

    partner_delivery_mode = fields.Selection(
        string='Delivery Mode',
        related='partner_id.delivery_mode',
        readonly=False
    )


    @api.constrains('partner_street', 'partner_city', 'partner_emirate', 'partner_country')
    def _check_uae_partner_fields(self):

        uae_codes = ['AE']
        for order in self:
            partner = order.partner_id
            if not partner:
                continue
            if partner.country_id and partner.country_id.code in uae_codes:
                if not order.partner_delivery_mode:
                    raise ValidationError("Delivery Mode is mandatory for UAE partners.")
                if not order.partner_emirate:
                    raise ValidationError("Emirate is mandatory for UAE partners.")
                if not order.partner_city:
                    raise ValidationError("City is mandatory for UAE partners.")
                if not order.partner_street:
                    raise ValidationError("Address is mandatory for UAE partners.")
