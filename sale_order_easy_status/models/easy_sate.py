# -*- coding: utf-8 -*-
# License AGPL-3.0 or later (https://www.gnuorg/licenses/agpl.html).

from odoo import api, fields, models, _


class EasyState(models.Model):
    _name = "easy.state"
    _description = "Easy state replace"

    model = fields.Char("Model name")
    state = fields.Char("Standard state")
    easy_sate = fields.Char("Easy state")
