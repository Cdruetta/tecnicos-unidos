"""Tabla de tarifas de trabajos con la lista de octubre 2026

Revision ID: 0002_pricing_items
Revises: 0001_initial
Create Date: 2026-12-18

"""
from alembic import op
import sqlalchemy as sa

revision = "0002_pricing_items"
down_revision = "0001_initial"
branch_labels = None
depends_on = None


# (sección, subsección, servicio, precio, nota)
ITEMS = [
    ("General", None, "Vigencia", None,
     "Lista completa de Técnicos Unidos, Villa María y la región, octubre 2026. "
     "Los valores son de mano de obra y no incluyen IVA."),

    ("Diagnóstico", None, "Diagnóstico", None,
     "20% de la mano de obra presupuestada, con un valor mínimo de $21.000."),
    ("Diagnóstico", None, "Política de cobro", None,
     "Cada empresa decide si cobra o no el diagnóstico, según su política de trabajo."),

    ("Software", None, "Inicialización de equipo nuevo (programas básicos)", 50000, None),
    ("Software", None, "Inicialización de equipo nuevo (programas básicos y Windows)", 70000, None),
    ("Software", None, "Formateo + instalación de programas básicos + backup hasta 100 GB", 90000, None),
    ("Software", None, "Backup de datos: cada 250 GB extras", 25000, None),
    ("Software", None, "Backup en más de una unidad (ej.: en el equipo y en un disco externo)", 25000, None),
    ("Software", None, "Mantenimiento y limpieza de virus y optimización", 56000, None),
    ("Software", None, "Programas específicos: un solo programa", 30000, None),
    ("Software", None, "Programas específicos: pack por tres programas", 50000, None),
    ("Software", None, "Programas específicos: por cada programa extra al pack", 20000, None),

    ("Hardware", None, "Armado de PC común (solo armado)", 50000, None),
    ("Hardware", None, "Armado de PC gamer (solo armado)", 70000, None),
    ("Hardware", None, "Armado de PC gamer con refrigeración líquida (nuevo)", 140000, None),
    ("Hardware", None, "Mantenimiento de hardware: notebook", 75000, None),
    ("Hardware", None, "Mantenimiento de hardware: PC común", 60000, None),
    ("Hardware", None, "Mantenimiento de hardware: PC gamer", 100000, None),
    ("Hardware", None, "Instalación de hardware: notebook", 42000, None),
    ("Hardware", None, "Instalación de hardware: PC común", 30000, None),
    ("Hardware", None, "Instalación de hardware: PC gamer", 54000, None),
    ("Hardware", None, "Reparación de bisagras de notebook", 90000, None),
    ("Hardware", None, "Reparación de pin de carga o botones de notebook", 90000, None),
    ("Hardware", None, "Cambio de teclado de notebook (común)", 55000, None),
    ("Hardware", None, "Cambio de teclado de notebook (complejos)", 75000, None),
    ("Hardware", None, "Cambio de pantalla de notebook", 56000, None),
    ("Hardware", None, "Equipos marca Apple", None, "Se cobra el doble."),

    ("Impresoras", "Inkjet", "Inkjet simple función", 45000, None),
    ("Impresoras", "Inkjet", "HP Inkjet multifunción común", 52000, None),
    ("Impresoras", "Inkjet", "Epson chorro de tinta series CX-TX", 72000, None),
    ("Impresoras", "Inkjet", "Epson chorro de tinta series XP", 58000, None),
    ("Impresoras", "Inkjet", "Destapado de cabezal", 82000, None),

    ("Impresoras", 'Serie "L" A4 (ej.: L380, L3110)', "Destapado de cabezal", 98000, None),
    ("Impresoras", 'Serie "L" A4 (ej.: L380, L3110)', "Mantenimiento y limpieza", 98000, None),
    ("Impresoras", 'Serie "L" A4 (ej.: L380, L3110)', "Destapado de cabezal + mantenimiento y limpieza", 165000, None),

    ("Impresoras", 'Serie fotográfico A4 (ej.: L800, L805)', "Destapado de cabezal", 128000, None),
    ("Impresoras", 'Serie fotográfico A4 (ej.: L800, L805)', "Mantenimiento y limpieza", 128000, None),
    ("Impresoras", 'Serie fotográfico A4 (ej.: L800, L805)', "Destapado de cabezal + mantenimiento y limpieza", 214000, None),

    ("Impresoras", "A3 (ej.: L1300)", "Destapado de cabezal", 195000, None),
    ("Impresoras", "A3 (ej.: L1300)", "Mantenimiento y limpieza", 218000, None),
    ("Impresoras", "A3 (ej.: L1300)", "Destapado de cabezal + mantenimiento y limpieza", 388000, None),

    ("Impresoras", "Otras impresoras", "Láser A4 simple función", 71000, None),
    ("Impresoras", "Otras impresoras", "Láser formato medio", 127000, None),
    ("Impresoras", "Otras impresoras", "Láser gran formato o multifunción", 240000, None),
    ("Impresoras", "Otras impresoras", "Matriz de punto", 71000, None),
    ("Impresoras", "Otras impresoras", "Tinta de sublimación o comestible", None, "Se cobra un 20% más."),
    ("Impresoras", "Otras impresoras", "Sistema continuo adaptado", None,
     'Los equipos con sistema continuo adaptado o las impresoras HP con sistema continuo '
     'entran en la categoría serie "L".'),

    ("Otros", None, "Descarga externa", 29000, None),
    ("Otros", None, "Desbloqueo de contadores", 42000, None),
    ("Otros", None, "Descarga externa + desbloqueo", 55000, None),

    ("Otros servicios", None, "Atención remota (por cada media hora)", 28000, None),
    ("Otros servicios", None, "Atención en domicilio (por cada media hora), radio hasta 3 km", 36000, None),
    ("Otros servicios", None, "Atención en domicilio (extra por kilómetro)", 5000, None),
    ("Otros servicios", None, "Cambio de cable cargador", 20000, None),

    ("Instalaciones de red", None,
     "Atención en domicilio (por cada media hora), radio hasta 3 km", 37000, None),
    ("Instalaciones de red", None, "Instalación de routers y otros", 46000, None),
    ("Instalaciones de red", None, "Extra por cada dispositivo", 16000, None),

    ("Reparaciones de placas", None, "Reparación de placa de notebook o reballing", None,
     "Cuesta el 20% del valor del equipo a reparar. El costo mínimo es de $190.000 "
     "y el máximo de $290.000."),

    ("Notas", None, "Valores referenciales", None,
     "Los valores son referenciales mínimos; cada servicio técnico puede aplicar "
     "los aumentos que considere necesarios."),
    ("Notas", None, "Alcance de los precios", None,
     "Los precios corresponden solo a la mano de obra; no incluyen repuestos, "
     "insumos ni otros elementos."),
    ("Notas", None, "Reparaciones múltiples", None,
     "Si se hace más de una reparación en un equipo, cada empresa puede descontar "
     "hasta el 50% en el segundo ítem."),
    ("Notas", None, "IVA", None, "Los precios no incluyen IVA."),
]


def upgrade() -> None:
    table = op.create_table(
        "pricing_items",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("section", sa.String(100), nullable=False),
        sa.Column("subsection", sa.String(100)),
        sa.Column("name", sa.String(200), nullable=False),
        sa.Column("price", sa.Integer),
        sa.Column("note", sa.Text),
        sa.Column("sort_order", sa.Integer, default=0, nullable=False),
        sa.Column("is_active", sa.Boolean, default=True, nullable=False),
        sa.Column(
            "created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False
        ),
        sa.Column(
            "updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False
        ),
    )
    op.create_index("ix_pricing_items_order", "pricing_items", ["sort_order", "id"])
    op.create_index("ix_pricing_items_section", "pricing_items", ["section"])

    op.bulk_insert(
        table,
        [
            {
                "section": section,
                "subsection": subsection,
                "name": name,
                "price": price,
                "note": note,
                "sort_order": (i + 1) * 10,
                "is_active": True,
            }
            for i, (section, subsection, name, price, note) in enumerate(ITEMS)
        ],
    )


def downgrade() -> None:
    op.drop_index("ix_pricing_items_section", table_name="pricing_items")
    op.drop_index("ix_pricing_items_order", table_name="pricing_items")
    op.drop_table("pricing_items")
