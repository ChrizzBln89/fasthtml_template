from fasthtml.common import *


def data_table(headers, rows):
    return Div(cls="overflow-x-auto")(
        Table(cls="table table-zebra")(
            Thead(Tr(*[Th(h) for h in headers])),
            Tbody(*[Tr(*[Td(cell) for cell in row]) for row in rows]),
        ),
    )
