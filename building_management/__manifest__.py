# -*- coding: utf-8 -*-
{
    "name": "Building Management",
    "category": "Tools",
    "description": """Building Management.""",
    "author": "Gabriel Valdez",
    "website": "https://google.com",
    "depends": [
        "base",
        "account",
    ],
    "data": [
        "views/menu.xml",
        "security/ir.model.access.csv",

        "views/building_registry.xml",
        "views/apartment_registry.xml",
        "views/building_expense.xml",
        
        "wizard/expense_collector.xml",
    ],
    "installable": True,
    "auto_install": False,
    "application": False,
    "license": "LGPL-3",
}
