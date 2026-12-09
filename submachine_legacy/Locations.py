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
    LocationNames.s1_fuse:                  LocationData( 101,  124, "rg_s1_main", {}, 0, (108, 124)),
    LocationNames.s1_pearl:                 LocationData( 102,  127, "rg_s1_main", {
                                                ItemNames.s1_valve: 1}, 0, (110, 114, 125)),
    LocationNames.s1_coin:                  LocationData( 103,  119, "rg_s1_main", {}),
    LocationNames.s1_tile_a:                LocationData( 104,  113, "rg_s1_main", {
                                                ItemNames.s1_fuse: 1}, 0, (121,)),
    LocationNames.s1_tile_b:                LocationData( 105,  109, "rg_s1_main", {
                                                ItemNames.s1_pearl: 1}),
    LocationNames.s1_tile_c:                LocationData( 106,  117, "rg_s1_main", {}, 0, (105, 107, 120)),
    LocationNames.s1_tile_d:                LocationData( 107,  126, "rg_s1_main", {}),
    LocationNames.s1_valve:                 LocationData( 108,  128, "rg_s1_main", {}, 0, (101, 102)),
    LocationNames.s1_lever_wheel:           LocationData( 109,   92, "rg_s1_intro", {}),
    LocationNames.note_s1_diary_1:          LocationData( 110,  120, "rg_s1_main", {}),
    #LocationNames.note_s1_variations:       LocationData( 111,  129, "rg_s1_main", {}, 5),
    LocationNames.s1_secret_104:            LocationData( 112,  104, "rg_s1_main", {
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
    #LocationNames.s1_monolith_1:              LocationData( 113, 2335, "rg_s1_monolith_1", {}),
}

s0_location_table: Dict[str, LocationData] = {
    LocationNames.s0_plate:                 LocationData(   1,   17, "rg_s0_inside_2", {}),
    LocationNames.s0_tongue_1:              LocationData(   2,    2, "rg_s0_outside", {}),
    LocationNames.s0_tongue_2:              LocationData(   3,    3, "rg_s0_outside", {}),
    LocationNames.s0_lighter:               LocationData(   4,    5, "rg_s0_inside_1", {}),
    LocationNames.s0_key_1:                 LocationData(   5,   18, "rg_s0_inside_2", {}),
    LocationNames.s0_key_2:                 LocationData(   6,   19, "rg_s0_inside_2", {}),
    LocationNames.s0_key_3:                 LocationData(   7,   17, "rg_s0_inside_2", {}),
    #LocationNames.s0_monolith_16:              LocationData(   8, 2443, "rg_s0_monolith_16", {}),
}

s2_location_table: Dict[str, LocationData] = {
    LocationNames.s2_cog:                   LocationData( 201,  206, "rg_s2_bottom", {}),
    LocationNames.s2_key_1:                 LocationData( 202,  238, "rg_s2_sewer", {}),
    LocationNames.s2_key_2:                 LocationData( 203,  313, "rg_s2_1st_floor", {}),
    LocationNames.s2_key_3:                 LocationData( 204,  284, "rg_s2_1st_floor", {}),
    LocationNames.s2_key_4:                 LocationData( 205,  280, "rg_s2_bathroom", {}),
    LocationNames.s2_coil_1:                LocationData( 206,  233, "rg_s2_sewer", {}),
    LocationNames.s2_coil_2:                LocationData( 207,  281, "rg_s2_1st_floor", {}),
    LocationNames.s2_pamphlet:              LocationData( 208,  271, "rg_s2_1st_floor", {}),
    LocationNames.s2_fuse:                  LocationData( 209,  278, "rg_s2_digout", {}),
    LocationNames.s2_movie_ram:             LocationData( 210,  294, "rg_s2_2nd_floor", {}),
    LocationNames.s2_handle:                LocationData( 211,  249, "rg_s2_sewer", {}),
    LocationNames.s2_id_card:               LocationData( 212,  314, "rg_s2_1st_floor", {
                                                ItemNames.s2_light_bulb: 1,
                                                ItemNames.s2_movie_ram: 1}, 0, (265,)), # 314 is zoom from 265
    LocationNames.s2_light_bulb:            LocationData( 213,  296, "rg_s2_2nd_floor", {}, 0, (271, 298)), # 298 is zoom from 296
    LocationNames.s2_relay:                 LocationData( 214,  216, "rg_s2_1st_floor", {}), # zoom from 215
    LocationNames.s2_energy_crystal:        LocationData( 215,  212, "rg_s2_bottom", {}), # zoom from 201
    LocationNames.s2_secret_206:            LocationData( 216,  206, "rg_s2_bottom", {}),
    LocationNames.s2_secret_264:            LocationData( 217,  264, "rg_s2_1st_floor", {}),
    LocationNames.s2_secret_270:            LocationData( 218,  270, "rg_s2_1st_floor", {}),
    LocationNames.s2_secret_277:            LocationData( 219,  277, "rg_s2_digout", {}),
    LocationNames.s2_secret_236:            LocationData( 220,  236, "rg_s2_sewer", {}),
    LocationNames.s2_secret_303:            LocationData( 221,  303, "rg_s2_top", {}),
    LocationNames.s2_secret_299_1:          LocationData( 222,  299, "rg_s2_2nd_floor", {}), # zoom from 297
    LocationNames.s2_secret_299_2:          LocationData( 223,  299, "rg_s2_2nd_floor", {}),
    LocationNames.s2_secret_299_3:          LocationData( 224,  299, "rg_s2_2nd_floor", {}),
    LocationNames.s2_secret_299_4:          LocationData( 225,  299, "rg_s2_2nd_floor", {}),
    LocationNames.note_s2_diary_2:          LocationData( 226,  295, "rg_s2_2nd_floor", {}), # zoom from 293
    LocationNames.note_s2_letter_to_liz:    LocationData( 227,  245, "rg_s2_sewer", {}),
    LocationNames.note_s2_cat:              LocationData( 228,  279, "rg_s2_1st_floor", {}),
    LocationNames.note_s2_self:             LocationData( 229,  297, "rg_s2_2nd_floor", {}),
    LocationNames.note_s2_portal:           LocationData( 230,  308, "rg_s2_top", {}),
    #LocationNames.s2_monolith_2:              LocationData( 231, 2813, "rg_s2_monolith_2", {}),
}

s4_location_table: Dict[str, LocationData] = {
    LocationNames.s4_chimney_brush:         LocationData( 401,  410, "rg_s4_attic", {}),
    LocationNames.s4_gas_handle:            LocationData( 402,  412, "rg_s4_attic", {}),
    LocationNames.s4_rubber_tube:           LocationData( 403,  409, "rg_s4_attic", {}),
    LocationNames.s4_soap:                  LocationData( 404,  422, "rg_s4_lab", {}),
    LocationNames.s4_knife:                 LocationData( 405,  481, "rg_s4_ancient_section_1", {}),
    LocationNames.s4_orb:                   LocationData( 406,  460, "rg_s4_looping_traps", {}, 0, (461, 462, 463, 465, 466)),
    LocationNames.s4_stone_blockade:        LocationData( 407,  481, "rg_s4_ancient_section_1", {}, 0, (480,)),
    LocationNames.s4_stone_key:             LocationData( 408,  479, "rg_s4_ancient_section_1", {}, 0, (480,)),
    LocationNames.s4_turbine:               LocationData( 409,  450, "rg_s4_lighthouse_digouts", {
                                                ItemNames.s4_hammer: 1,
                                                }, 0, (445,), ("rg_s4_brick_room",)),
    LocationNames.s4_beaker_1:              LocationData( 410,  419, "rg_s4_lab", {}),
    LocationNames.s4_beaker_2:              LocationData( 411,  422, "rg_s4_lab", {
                                                ItemNames.s4_beaker_1: 1,
                                                ItemNames.s4_valve: 1,
                                                ItemNames.s4_hammer: 1,
                                                }),
    LocationNames.s4_beaker_3:              LocationData( 412,  425, "rg_s4_lab", {
                                                ItemNames.s4_rubber_tube: 1,
                                                ItemNames.s4_gas_handle: 1,
                                                ItemNames.s4_lighter: 1,
                                                ItemNames.s4_beaker_2: 1,
                                                ItemNames.s4_soap: 1,
                                                ItemNames.s4_vial_2: 1,
                                                ItemNames.s4_naphthalene: 1,
                                                }),
    LocationNames.s4_cd:                    LocationData( 413,  423, "rg_s4_lab", {}),
    LocationNames.s4_arm:                   LocationData( 414,  456, "rg_s4_ship_3", {
                                                ItemNames.s4_key_1: 1,
                                                }),
    LocationNames.s4_key_1:                 LocationData( 415,  432, "rg_s4_basement_section", {
                                                ItemNames.s4_orb: 1,
                                                ItemNames.s4_cd: 1,
                                                ItemNames.s4_coil_1: 1,
                                                }, 0, (431, 435, 436, 437, 438)),
    LocationNames.s4_key_2:                 LocationData( 416,  400, "rg_s4_attic", {
                                                ItemNames.s4_chimney_brush: 1,
                                                }, 0, (405,), ("rg_s4_roof",)),
    LocationNames.s4_key_3:                 LocationData( 417,  411, "rg_s4_attic", {}),
    LocationNames.s4_naphthalene:           LocationData( 418,  413, "rg_s4_attic", {}), # zoom from 408
    LocationNames.s4_sceptre:               LocationData( 419,  442, "rg_s4_tomb_trap_b", {
                                                ItemNames.s4_vial_3: 1,
                                                }),
    LocationNames.s4_screwdriver:           LocationData( 420,  425, "rg_s4_lab", {}),
    LocationNames.s4_vial_1:                LocationData( 421,  425, "rg_s4_lab", {
                                                ItemNames.s4_rubber_tube: 1,
                                                ItemNames.s4_gas_handle: 1,
                                                ItemNames.s4_lighter: 1,
                                                ItemNames.s4_beaker_2: 1,
                                                ItemNames.s4_soap: 1,
                                                ItemNames.s4_vial_2: 1,
                                                }),
    LocationNames.s4_vial_2:                LocationData( 422,  424, "rg_s4_lab", {}),
    LocationNames.s4_vial_3:                LocationData( 423,  422, "rg_s4_lab", {
                                                ItemNames.s4_vial_1: 1,
                                                ItemNames.s4_valve: 1,
                                                ItemNames.s4_hammer: 1,
                                                }),
    LocationNames.s4_funnel:                LocationData( 424,  426, "rg_s4_lab", {}),
    LocationNames.s4_tile_a:                LocationData( 425,  480, "rg_s4_ancient_section_1", {
                                                ItemNames.s4_knife: 1,
                                                }, 0, (469,), ("rg_s4_ancient_section_2",)),
    LocationNames.s4_tile_b:                LocationData( 426,  478, "rg_s4_ancient_section_1", {}, 0, (480,)),
    LocationNames.s4_tile_c:                LocationData( 427,  470, "rg_s4_ancient_section_2", {}, 0, (480,)),
    LocationNames.s4_tile_d:                LocationData( 428,  477, "rg_s4_ancient_section_1", {}, 0, (480,)),
    LocationNames.s4_valve:                 LocationData( 429,  404, "rg_s4_attic", {
                                                ItemNames.s4_screwdriver: 1,
                                                }),
    LocationNames.s4_coil_1:                LocationData( 430,  474, "rg_s4_ancient_section_3", {}),
    LocationNames.s4_lighter:               LocationData( 431,  418, "rg_s4_lab", {}),
    LocationNames.s4_hammer:                LocationData( 432,  401, "rg_s4_roof", {}),
    LocationNames.s4_secret_410:            LocationData( 433,  410, "rg_s4_attic", {}),
    LocationNames.s4_secret_482:            LocationData( 434,  482, "rg_s4_ancient_section_1", {}),
    LocationNames.s4_secret_475:            LocationData( 435,  475, "rg_s4_ancient_section_2", {}),
    LocationNames.s4_secret_467:            LocationData( 436,  467, "rg_s4_looping_traps", {}),
    LocationNames.s4_secret_437:            LocationData( 437,  437, "rg_s4_basement_section", {}),
    LocationNames.s4_secret_447:            LocationData( 438,  447, "rg_s4_lighthouse_digouts", {}, 0,
                                                (427, 481, 443, 453), # technically there should be an extra region between lab and transporter that has the bell...
                                                ("rg_s4_transporter", "rg_s4_ancient_section_1", "rg_s4_tomb_trap_b", "rg_s4_ship_1")), # ...but this is unnecessary
    LocationNames.s4_secret_417:            LocationData( 439,  417, "rg_s4_lab", {
                                                ItemNames.s4_coil_1: 1,
                                                }, 0, (435,), ("rg_s4_basement_section",)),
    LocationNames.s4_secret_453:            LocationData( 440,  453, "rg_s4_ship_1", {
                                                ItemNames.s4_screwdriver: 1,
                                                }),
    LocationNames.s4_secret_443:            LocationData( 441,  443, "rg_s4_tomb_trap_b", {}),
    LocationNames.s4_secret_471:            LocationData( 442,  471, "rg_s4_golden_statue", {}),
    #LocationNames.note_s4_coords:           LocationData( 443,  416, "rg_s4_lab", {}),
    LocationNames.note_s4_lab_1:            LocationData( 444,  420, "rg_s4_lab", {}),
    LocationNames.note_s4_lab_2:            LocationData( 445,  421, "rg_s4_lab", {}),
    LocationNames.note_s4_fluid:            LocationData( 446,  425, "rg_s4_lab", {}),
    LocationNames.note_s4_portal:           LocationData( 447,  429, "rg_s4_transporter", {}),
    LocationNames.note_s4_coil:             LocationData( 448,  473, "rg_s4_ancient_section_3", {}),
    LocationNames.note_s4_basement:         LocationData( 449,  432, "rg_s4_basement_section", {}),
    LocationNames.note_s4_broken:           LocationData( 450,  436, "rg_s4_basement_section", {}),
    LocationNames.note_s4_human:            LocationData( 451,  447, "rg_s4_lighthouse_digouts", {}),
    LocationNames.note_s4_ship:             LocationData( 452,  451, "rg_s4_ship_1", {}),
    LocationNames.note_s4_bunny:            LocationData( 453,  445, "rg_s4_brick_room", {}),
    LocationNames.note_s4_loop:             LocationData( 454,  468, "rg_s4_looping_traps", {}),
    LocationNames.note_s4_clues:            LocationData( 455,  439, "rg_s4_tomb_trap_a", {}),
    LocationNames.note_s4_water:            LocationData( 456,  443, "rg_s4_tomb_trap_b", {}),
    #LocationNames.s4_monolith_4:              LocationData( 457, 2508, "rg_s4_monolith_4", {}),
    #LocationNames.s4_monolith_5:              LocationData( 458, 2076, "rg_s4_monolith_5", {}),
}


ch_to_loc_table: dict = {
"s0": s0_location_table,
"s1": s1_location_table,
"s2": s2_location_table,
"s4": s4_location_table,
}

location_id_table = {loc: data.loc_id for loc_table in ch_to_loc_table.values() for loc, data in loc_table.items()}
