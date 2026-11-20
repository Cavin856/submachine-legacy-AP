from typing import Dict, NamedTuple

from BaseClasses import Location
from . import LocationNames
from . import ItemNames

class SubLegacyLocation(Location):
    game = "Submachine Legacy"

class LocationData(NamedTuple):
    loc_id: int
    screen: int                 # screen ID of the location in game
    region: str
    rule: dict
    layer: int = 0              # submachine layer, if applicable
    extra_screens: tuple = ()     # extra screens that may be required
    extra_regions: tuple = ()     # extra regions that may be required



s1_location_table: Dict[str, LocationData] = {
    LocationNames.s1_fuse:                  LocationData( 100,  124, "rg_s1_main", {}, 0, (108, 124)),
    LocationNames.s1_pearl:                 LocationData( 101,  127, "rg_s1_main", {
                                                ItemNames.s1_valve: 1}, 0, (110, 114, 125)),
    LocationNames.s1_coin:                  LocationData( 102,  119, "rg_s1_main", {}),
    LocationNames.s1_tile_a:                LocationData( 103,  113, "rg_s1_main", {
                                                ItemNames.s1_fuse: 1}, 0, (121)),
    LocationNames.s1_tile_b:                LocationData( 104,  109, "rg_s1_main", {
                                                ItemNames.s1_pearl: 1}),
    LocationNames.s1_tile_c:                LocationData( 105,  117, "rg_s1_main", {}, 0, (105, 107, 120)),
    LocationNames.s1_tile_d:                LocationData( 106,  126, "rg_s1_main", {}),
    LocationNames.s1_valve:                 LocationData( 107,  128, "rg_s1_main", {}, 0, (101, 102)),
    LocationNames.s1_lever_wheel:           LocationData( 108,   92, "rg_s1_intro", {}),
    LocationNames.note_s1_diary_1:          LocationData( 109,  120, "rg_s1_main", {}),
    #LocationNames.note_s1_variations:       LocationData( 110,  129, "rg_s1_main", {}, 5),
    LocationNames.s1_secret:                LocationData( 111,  104, "rg_s1_main", {
                                                ItemNames.s1_tile_a: 1,
                                                ItemNames.s1_tile_b: 1,
                                                ItemNames.s1_tile_c: 1,
                                                ItemNames.s1_tile_d: 1,
                                                ItemNames.s1_fuse: 1,
                                                ItemNames.s1_pearl: 1,
                                                ItemNames.s1_valve: 1,
                                                }, 0, ( # every single light on the panel is a variable the game checks for, but in vanilla, most are triggered by the time you get there
                                                101, 102, 103, 105, 107, 108, 109, 110, 111, 113, 114, 115, 117, 119, # screen 123 is code input, is required if zooms are shuffled
                                                120, 121, 124, 125, 126, 127, 128)), # runes and four-digit codes just need to be any non-default value, not specifically the correct ones
    #LocationNames.s1_monolith:              LocationData( 112, 2335, "rg_s1_monolith", {}),
}

s0_location_table: Dict[str, LocationData] = {
    LocationNames.s0_plate:                 LocationData(   0,   17, "rg_s0_inside_2", {}),
    LocationNames.s0_tongue_1:              LocationData(   1,    2, "rg_s0_outside", {}),
    LocationNames.s0_tongue_2:              LocationData(   2,    3, "rg_s0_outside", {}),
    LocationNames.s0_lighter:               LocationData(   3,    5, "rg_s0_inside_1", {}),
    LocationNames.s0_key_1:                 LocationData(   4,   18, "rg_s0_inside_2", {}),
    LocationNames.s0_key_2:                 LocationData(   5,   19, "rg_s0_inside_2", {}),
    LocationNames.s0_key_3:                 LocationData(   6,   17, "rg_s0_inside_2", {}),
    #LocationNames.s0_monolith:              LocationData(   7, 2443, "rg_s0_monolith", {}),
}

s2_location_table: Dict[str, LocationData] = {
    LocationNames.s2_cog:                   LocationData( 200,  206, "rg_s2_bottom", {}),
    LocationNames.s2_key_1:                 LocationData( 201,  238, "rg_s2_sewer", {}),
    LocationNames.s2_key_2:                 LocationData( 202,  313, "rg_s2_1st_floor", {}),
    LocationNames.s2_key_3:                 LocationData( 203,  284, "rg_s2_1st_floor", {}),
    LocationNames.s2_key_4:                 LocationData( 204,  280, "rg_s2_bathroom", {}),
    LocationNames.s2_coil_1:                LocationData( 205,  233, "rg_s2_sewer", {}),
    LocationNames.s2_coil_2:                LocationData( 206,  281, "rg_s2_1st_floor", {}),
    LocationNames.s2_pamphlet:              LocationData( 207,  271, "rg_s2_1st_floor", {}),
    LocationNames.s2_fuse:                  LocationData( 208,  278, "rg_s2_digout", {}),
    LocationNames.s2_movie_ram:             LocationData( 209,  294, "rg_s2_2nd_floor", {}),
    LocationNames.s2_handle:                LocationData( 210,  249, "rg_s2_sewer", {}),
    LocationNames.s2_id_card:               LocationData( 211,  314, "rg_s2_1st_floor", {
                                                ItemNames.s2_light_bulb: 1,
                                                ItemNames.s2_movie_ram: 1}, 0, (265)), # 314 is zoom from 265
    LocationNames.s2_light_bulb:            LocationData( 212,  296, "rg_s2_2nd_floor", {}, 0, (271, 298)), # 298 is zoom from 296
    LocationNames.s2_relay:                 LocationData( 213,  216, "rg_s2_1st_floor", {}), # zoom from 215
    LocationNames.s2_energy_crystal:        LocationData( 214,  212, "rg_s2_bottom", {}), # zoom from 201
    LocationNames.s2_secret_206:            LocationData( 215,  206, "rg_s2_bottom", {}),
    LocationNames.s2_secret_264:            LocationData( 216,  264, "rg_s2_1st_floor", {}),
    LocationNames.s2_secret_270:            LocationData( 217,  270, "rg_s2_1st_floor", {}),
    LocationNames.s2_secret_277:            LocationData( 218,  277, "rg_s2_digout", {}),
    LocationNames.s2_secret_236:            LocationData( 219,  236, "rg_s2_sewer", {}),
    LocationNames.s2_secret_303:            LocationData( 220,  303, "rg_s2_top", {}),
    LocationNames.s2_secret_299_1:          LocationData( 221,  299, "rg_s2_2nd_floor", {}), # zoom from 297
    LocationNames.s2_secret_299_2:          LocationData( 222,  299, "rg_s2_2nd_floor", {}),
    LocationNames.s2_secret_299_3:          LocationData( 223,  299, "rg_s2_2nd_floor", {}),
    LocationNames.s2_secret_299_4:          LocationData( 224,  299, "rg_s2_2nd_floor", {}),
    LocationNames.note_s2_diary_2:          LocationData( 225,  295, "rg_s2_2nd_floor", {}), # zoom from 293
    LocationNames.note_s2_letter_to_liz:    LocationData( 226,  245, "rg_s2_sewer", {}),
    LocationNames.note_s2_cat:              LocationData( 227,  279, "rg_s2_1st_floor", {}),
    LocationNames.note_s2_self:             LocationData( 228,  297, "rg_s2_2nd_floor", {}),
    LocationNames.note_s2_portal:           LocationData( 229,  308, "rg_s2_top", {}),
    #LocationNames.s2_monolith:              LocationData( 230, 2813, "rg_s2_monolith", {}),
}




ch_to_loc_table: dict = {
"s0": s0_location_table,
"s1": s1_location_table,
"s2": s2_location_table,
}

location_id_table = {loc: data.loc_id for loc_table in ch_to_loc_table.values() for loc, data in loc_table.items()}
