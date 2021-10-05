# -*- coding: utf-8 -*-
# License AGPL-3.0 or later (https://www.gnuorg/licenses/agpl.html).

from odoo import api, fields, models, _


class SaleOrder(models.Model):
    _inherit = "sale.order"

    def _default_easy_state(self):
        if self:
            easy_sate = False
            if not isinstance(self.id, models.NewId):
                easy_sate = self.env['easy.state'].search([('model', '=', 'sale.order'), ('sate'), '=', self.state], limit=1)
            if not easy_sate:
                easy_sate = 'open'
            return easy_sate

    easy_state = fields.Selection([
        ('open', 'Open sale'),
        ('finished', 'Sale is Closed/Finished'),
        ('cancel', 'Canceled')], string='Easy status',
        default=lambda self: self._default_easy_state())

    @api.onchange('state')
    def _onchange_state(self):
        for sale in self:
            if not isinstance(sale.id, models.NewId):
                easy_sate = self.env['easy.state'].search([('model', '=', 'sale.order'), ('sate'), '=', sale.state], limit=1)
                if easy_sate:
                    sale.easy_state = easy_sate
                else:
                    sale.easy_state = 'open'


class SaleOrderLine(models.Model):
    _inherit = "sale.order.line"

    date_order = fields.Datetime(string='Order Date', related="order_id.date_order")
