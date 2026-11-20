from typing import Dict, NamedTuple

from BaseClasses import Item, ItemClassification
from . import ItemNames

class SubLegacyItem(Item):
    game = "Submachine Legacy"

class ItemData(NamedTuple):
    item_id: int        # item ID, same as the location ID of where you normally find the item
    quantity: int       # number of copies to add to the pool
    duplicate: bool     # whether the item appears in multiple chapters
    type: ItemClassification = ItemClassification.progression

s1_item_table: Dict[str, ItemData] = {
    ItemNames.s1_fuse:                  ItemData( 100, 1, True),
    ItemNames.s1_coin:                  ItemData( 101, 1, False, ItemClassification.filler),
    ItemNames.s1_pearl:                 ItemData( 102, 1, True),
    ItemNames.s1_tile_a:                ItemData( 103, 1, True),
    ItemNames.s1_tile_b:                ItemData( 104, 1, True),
    ItemNames.s1_tile_c:                ItemData( 105, 1, True),
    ItemNames.s1_tile_d:                ItemData( 106, 1, True),
    ItemNames.s1_valve:                 ItemData( 107, 1, True),
    ItemNames.s1_lever_wheel:           ItemData( 108, 1, False),
    ItemNames.note_s1_diary_1:          ItemData( 109, 1, False, ItemClassification.filler),
    #ItemNames.note_s1_variations:       ItemData( 110, 1, False, ItemClassification.filler),
    ItemNames.s1_secret:                ItemData( 111, 1, False, ItemClassification.filler),
}

s0_item_table: Dict[str, ItemData] = {
    ItemNames.s0_plate:                 ItemData(   0, 1, False, ItemClassification.filler),
    ItemNames.s0_tongue_1:              ItemData(   1, 1, False),
    ItemNames.s0_tongue_2:              ItemData(   2, 1, False),
    ItemNames.s0_lighter:               ItemData(   3, 1, True),
    ItemNames.s0_key_1:                 ItemData(   4, 1, False, ItemClassification.filler),
    ItemNames.s0_key_2:                 ItemData(   5, 1, False, ItemClassification.filler),
    ItemNames.s0_key_3:                 ItemData(   6, 1, False, ItemClassification.filler),
}

s2_item_table: Dict[str, ItemData] = {
    ItemNames.s2_cog:                   ItemData( 200, 1, False),
    ItemNames.s2_key_1:                 ItemData( 201, 1, False),
    ItemNames.s2_key_2:                 ItemData( 202, 1, False),
    ItemNames.s2_key_3:                 ItemData( 203, 1, False),
    ItemNames.s2_key_4:                 ItemData( 204, 1, False),
    ItemNames.s2_coil_1:                ItemData( 205, 1, True),
    ItemNames.s2_coil_2:                ItemData( 206, 1, True),
    ItemNames.s2_pamphlet:              ItemData( 207, 1, False, ItemClassification.filler),
    ItemNames.s2_fuse:                  ItemData( 208, 1, False),
    ItemNames.s2_movie_ram:             ItemData( 209, 1, False),
    ItemNames.s2_handle:                ItemData( 210, 1, False),
    ItemNames.s2_id_card:               ItemData( 211, 1, False),
    ItemNames.s2_light_bulb:            ItemData( 212, 1, False),
    ItemNames.s2_relay:                 ItemData( 213, 1, True),
    ItemNames.s2_energy_crystal:        ItemData( 214, 1, True),
    ItemNames.s2_secret:                ItemData( 215,10, True, ItemClassification.filler),
    ItemNames.note_s2_diary_2:          ItemData( 216, 1, False, ItemClassification.filler),
    ItemNames.note_s2_letter_to_liz:    ItemData( 217, 1, False, ItemClassification.filler),
    ItemNames.note_s2_cat:              ItemData( 218, 1, False, ItemClassification.filler),
    ItemNames.note_s2_self:             ItemData( 219, 1, False, ItemClassification.filler),
    ItemNames.note_s2_portal:           ItemData( 220, 1, False, ItemClassification.filler),
}

ch_to_item_table: dict = {
"s0": s0_item_table,
"s1": s1_item_table,
"s2": s2_item_table,
}

item_id_table = {item: data.item_id for item_table in ch_to_item_table.values() for item, data in item_table.items()}
        