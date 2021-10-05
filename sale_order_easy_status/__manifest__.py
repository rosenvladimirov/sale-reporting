# -*- coding: utf-8 -*-
# License AGPL-3.0 or later (https://www.gnuorg/licenses/agpl.html).

{
    "name": "Sale order status easy view",
    "summary": "One two point status open/closed",
    "version": "11.0.1.0.0",
    "depends": [
        "sale",
    ],
    "author": "Rosen Vladimirov, BioPrint Ltd.",
    "license": "AGPL-3",
    "data": [
        "security/ir.model.access.csv",
        "views/easy_views.xml",
        "views/sale_views.xml",
    ],
    "category": "Sale",
    'installable': True,
}
