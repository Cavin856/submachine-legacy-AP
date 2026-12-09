from typing import Dict, NamedTuple

from BaseClasses import Item
from . import ItemNames

class SubLegacyItem(Item):
    game = "Submachine Legacy"

class ItemData(NamedTuple):
    item_id: int        # item ID, same as the location ID of where you normally find the item
    quantity: int       # number of copies to add to the pool
    duplicate: bool     # whether the item appears in multiple chapters
    type: str = "item"

s1_item_table: Dict[str, ItemData] = {
    ItemNames.s1_fuse:                  ItemData( 101, 1,  True),
    ItemNames.s1_coin:                  ItemData( 102, 1, False, "lore"),
    ItemNames.s1_pearl:                 ItemData( 103, 1,  True),
    ItemNames.s1_tile_a:                ItemData( 104, 1,  True),
    ItemNames.s1_tile_b:                ItemData( 105, 1,  True),
    ItemNames.s1_tile_c:                ItemData( 106, 1,  True),
    ItemNames.s1_tile_d:                ItemData( 107, 1,  True),
    ItemNames.s1_valve:                 ItemData( 108, 1,  True),
    ItemNames.s1_lever_wheel:           ItemData( 109, 1, False),
    ItemNames.note_s1_diary_1:          ItemData( 110, 1, False, "note"),
    #ItemNames.note_s1_variations:       ItemData( 111, 1, False, "note"),
    ItemNames.s1_secret:                ItemData( 112, 1, False),
}

s0_item_table: Dict[str, ItemData] = {
    ItemNames.s0_plate:                 ItemData(   1, 1, False),
    ItemNames.s0_tongue_1:              ItemData(   2, 1, False),
    ItemNames.s0_tongue_2:              ItemData(   3, 1, False),
    ItemNames.s0_lighter:               ItemData(   4, 1,  True),
    ItemNames.s0_key_1:                 ItemData(   5, 1, False),
    ItemNames.s0_key_2:                 ItemData(   6, 1, False),
    ItemNames.s0_key_3:                 ItemData(   7, 1, False),
}

s2_item_table: Dict[str, ItemData] = {
    ItemNames.s2_cog:                   ItemData( 201, 1, False),
    ItemNames.s2_key_1:                 ItemData( 202, 1, False),
    ItemNames.s2_key_2:                 ItemData( 203, 1, False),
    ItemNames.s2_key_3:                 ItemData( 204, 1, False),
    ItemNames.s2_key_4:                 ItemData( 205, 1, False),
    ItemNames.s2_coil_1:                ItemData( 206, 1,  True),
    ItemNames.s2_coil_2:                ItemData( 207, 1,  True),
    ItemNames.s2_pamphlet:              ItemData( 208, 1, False, "lore"),
    ItemNames.s2_fuse:                  ItemData( 209, 1, False),
    ItemNames.s2_movie_ram:             ItemData( 210, 1, False),
    ItemNames.s2_handle:                ItemData( 211, 1, False),
    ItemNames.s2_id_card:               ItemData( 212, 1, False),
    ItemNames.s2_light_bulb:            ItemData( 213, 1, False),
    ItemNames.s2_relay:                 ItemData( 214, 1,  True),
    ItemNames.s2_energy_crystal:        ItemData( 215, 1,  True),
    ItemNames.s2_secret:                ItemData( 216,10,  True, "secret"),
    ItemNames.note_s2_diary_2:          ItemData( 217, 1, False, "note"),
    ItemNames.note_s2_letter_to_liz:    ItemData( 218, 1, False, "note"),
    ItemNames.note_s2_cat:              ItemData( 219, 1, False, "note"),
    ItemNames.note_s2_self:             ItemData( 220, 1, False, "note"),
    ItemNames.note_s2_portal:           ItemData( 221, 1, False, "note"),
}

s4_item_table: Dict[str, ItemData] = {
    ItemNames.s4_chimney_brush:         ItemData( 401, 1, False),
    ItemNames.s4_gas_handle:            ItemData( 402, 1, False),
    ItemNames.s4_rubber_tube:           ItemData( 403, 1, False),
    ItemNames.s4_soap:                  ItemData( 404, 1,  True),
    ItemNames.s4_knife:                 ItemData( 405, 1,  True),
    ItemNames.s4_orb:                   ItemData( 406, 1, False),
    ItemNames.s4_stone_blockade:        ItemData( 407, 1, False),
    ItemNames.s4_stone_key:             ItemData( 408, 1,  True),
    ItemNames.s4_turbine:               ItemData( 409, 1, False),
    ItemNames.s4_beaker_1:              ItemData( 410, 1, False),
    ItemNames.s4_beaker_2:              ItemData( 411, 1, False),
    ItemNames.s4_beaker_3:              ItemData( 412, 1, False),
    ItemNames.s4_cd:                    ItemData( 413, 1, False),
    ItemNames.s4_arm:                   ItemData( 414, 1, False),
    ItemNames.s4_key_1:                 ItemData( 415, 1, False),
    ItemNames.s4_key_2:                 ItemData( 416, 1, False),
    ItemNames.s4_key_3:                 ItemData( 417, 1, False),
    ItemNames.s4_naphthalene:           ItemData( 418, 1, False),
    ItemNames.s4_sceptre:               ItemData( 419, 1, False),
    ItemNames.s4_screwdriver:           ItemData( 420, 1,  True),
    ItemNames.s4_vial_1:                ItemData( 421, 1, False),
    ItemNames.s4_vial_2:                ItemData( 422, 1, False),
    ItemNames.s4_vial_3:                ItemData( 423, 1, False),
    ItemNames.s4_funnel:                ItemData( 424, 1, False),
    ItemNames.s4_tile_a:                ItemData( 425, 1,  True),
    ItemNames.s4_tile_b:                ItemData( 426, 1,  True),
    ItemNames.s4_tile_c:                ItemData( 427, 1,  True),
    ItemNames.s4_tile_d:                ItemData( 428, 1,  True),
    ItemNames.s4_valve:                 ItemData( 429, 1,  True),
    ItemNames.s4_coil_1:                ItemData( 430, 1,  True),
    ItemNames.s4_lighter:               ItemData( 431, 1,  True),
    ItemNames.s4_hammer:                ItemData( 432, 1,  True),
    ItemNames.s4_secret:                ItemData( 433,10,  True, "secret"),
    ItemNames.note_s4_coords:           ItemData( 434, 1, False), # change this to "note" type later, for now it's progression
    ItemNames.note_s4_lab_1:            ItemData( 435, 1, False, "note"),
    ItemNames.note_s4_lab_2:            ItemData( 436, 1, False, "note"),
    ItemNames.note_s4_fluid:            ItemData( 437, 1, False, "note"),
    ItemNames.note_s4_portal:           ItemData( 438, 1, False, "note"),
    ItemNames.note_s4_coil:             ItemData( 439, 1, False, "note"),
    ItemNames.note_s4_basement:         ItemData( 440, 1, False, "note"),
    ItemNames.note_s4_broken:           ItemData( 441, 1, False, "note"),
    ItemNames.note_s4_human:            ItemData( 442, 1, False, "note"),
    ItemNames.note_s4_ship:             ItemData( 443, 1, False, "note"),
    ItemNames.note_s4_bunny:            ItemData( 444, 1, False, "note"),
    ItemNames.note_s4_loop:             ItemData( 445, 1, False, "note"),
    ItemNames.note_s4_clues:            ItemData( 446, 1, False, "note"),
    ItemNames.note_s4_water:            ItemData( 447, 1, False, "note"),
    #ItemNames.code_s4_lab:                  ItemData( 448, 1, False, "code"), # placeholder
    ItemNames.code_s4_ancient_section:      ItemData( 449, 1, False, "code"),
    ItemNames.code_s4_looping_traps:        ItemData( 450, 1, False, "code"),
    ItemNames.code_s4_basement_section:     ItemData( 451, 1, False, "code"),
    ItemNames.code_s4_lighthouse_digouts:   ItemData( 452, 1, False, "code"),
    ItemNames.code_s4_brick_room:           ItemData( 453, 1, False, "code"),
    ItemNames.code_s4_tomb_trap_a:          ItemData( 454, 1, False, "code"),
    ItemNames.code_s4_tomb_trap_b:          ItemData( 455, 1, False, "code"),
    ItemNames.code_s4_ship:                 ItemData( 456, 1, False, "code"),
    ItemNames.code_s4_golden_statue:        ItemData( 457, 1, False, "code"),
}





ch_to_item_table: dict = {
"s0": s0_item_table,
"s1": s1_item_table,
"s2": s2_item_table,
"s4": s4_item_table,
}

full_item_table: dict = {
**s0_item_table,
**s1_item_table,
**s2_item_table,
**s4_item_table,
}

item_id_table = {item: data.item_id for item, data in full_item_table.items()}
        