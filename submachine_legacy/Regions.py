from typing import Dict, List, NamedTuple

from BaseClasses import Region
from . import ItemNames

class SubLegacyRegion(Region):
    game = "Submachine Legacy"

class RegionData(NamedTuple):
    parent: str
    rule: dict
    layer: int = 0
    monolith: bool = False

s1_region_table: Dict[str, RegionData] = {
    "rg_s1_intro":              RegionData("Menu", {}),
    "rg_s1_main":               RegionData("rg_s1_intro", {
                                    ItemNames.s1_lever_wheel: 1,
                                    }),
    "rg_s1_end":                RegionData("rg_s1_main", {
                                    ItemNames.s1_tile_a: 1,
                                    ItemNames.s1_tile_b: 1,
                                    ItemNames.s1_tile_c: 1,
                                    ItemNames.s1_tile_d: 1,
                                    }),
    "rg_s1_monolith_1":         RegionData("rg_s1_main", {
                                    ItemNames.s1_secret: 1,
                                    }, 5, True),
}

s0_region_table: Dict[str, RegionData] = {
    "rg_s0_outside":            RegionData("Menu", {}),
    "rg_s0_inside_1":           RegionData("rg_s0_outside", {
                                    ItemNames.s0_tongue_1: 1,
                                    ItemNames.s0_tongue_2: 1,
                                    }),
    "rg_s0_inside_2":           RegionData("rg_s0_inside_1", {
                                    ItemNames.s0_lighter: 1,
                                    }),
    "rg_s0_end":                RegionData("rg_s0_inside_2", {
                                    ItemNames.s0_plate: 1,
                                    ItemNames.s0_key_1: 1,
                                    ItemNames.s0_key_2: 1,
                                    ItemNames.s0_key_3: 1,
                                    }),
}

s2_region_table: Dict[str, RegionData] = {
    "rg_s2_bottom":              RegionData("Menu", {}),
    "rg_s2_1st_floor":           RegionData("rg_s2_bottom", {
                                    ItemNames.s2_energy_crystal: 1,
                                    ItemNames.s2_cog: 1,
                                    }),
    "rg_s2_2nd_floor":           RegionData("rg_s2_1st_floor", {
                                    ItemNames.s2_key_1: 1,
                                    }),
    "rg_s2_bathroom":            RegionData("rg_s2_1st_floor", {
                                    ItemNames.s2_key_2: 1,
                                    }),
    "rg_s2_digout":              RegionData("rg_s2_1st_floor", {
                                    ItemNames.s2_key_3: 1,
                                    }),
    "rg_s2_sewer":               RegionData("rg_s2_1st_floor", {
                                    ItemNames.s2_key_4: 1,
                                    }),
    "rg_s2_top":                 RegionData("rg_s2_1st_floor", {
                                    ItemNames.s2_handle: 1,
                                    ItemNames.s2_relay: 1,
                                    }),
    "rg_s2_end":                 RegionData("rg_s2_top", {
                                    ItemNames.s2_fuse: 1,
                                    ItemNames.s2_coil_1: 1,
                                    ItemNames.s2_coil_2: 1,
                                    ItemNames.s2_id_card: 1,
                                    }),
    "rg_s2_monolith_2":          RegionData("rg_s2_digout", {
                                    ItemNames.s2_secret: 10,
                                    }, 4, True),
}

s4_region_table: Dict[str, RegionData] = {
    "rg_s4_roof":               RegionData("Menu", {}),
    "rg_s4_attic":              RegionData("rg_s4_roof", {
                                    ItemNames.s4_hammer: 1,
                                    }),
    "rg_s4_lab":                RegionData("rg_s4_attic", {
                                    ItemNames.s4_key_2: 1,
                                    }),
    "rg_s4_transporter":        RegionData("rg_s4_lab", {
                                    ItemNames.s4_key_3: 1,
                                    ItemNames.s4_funnel: 1,
                                    ItemNames.s4_beaker_3: 1,
                                    }),
    "rg_s4_ancient_section_1":  RegionData("rg_s4_transporter", {
                                    ItemNames.code_s4_ancient_section: 1,
                                    }),
    "rg_s4_ancient_section_2":  RegionData("rg_s4_ancient_section_1", {
                                    ItemNames.s4_stone_key: 1,
                                    ItemNames.s4_stone_blockade: 1,
                                    }),
    "rg_s4_ancient_section_3":  RegionData("rg_s4_ancient_section_1", {
                                    ItemNames.s4_tile_a: 1,
                                    ItemNames.s4_tile_b: 1,
                                    ItemNames.s4_tile_c: 1,
                                    ItemNames.s4_tile_d: 1,
                                    }),
    "rg_s4_looping_traps":      RegionData("rg_s4_transporter", {
                                    ItemNames.code_s4_looping_traps: 1,
                                    }),
    "rg_s4_basement_section":   RegionData("rg_s4_transporter", {
                                    ItemNames.code_s4_basement_section: 1,
                                    }),
    "rg_s4_lighthouse_digouts": RegionData("rg_s4_transporter", {
                                    ItemNames.code_s4_lighthouse_digouts: 1,
                                    }),
    "rg_s4_brick_room":         RegionData("rg_s4_transporter", {
                                    ItemNames.code_s4_brick_room: 1,
                                    }),
    "rg_s4_tomb_trap_a":        RegionData("rg_s4_transporter", {
                                    ItemNames.code_s4_tomb_trap_a: 1,
                                    }),
    "rg_s4_tomb_trap_b":        RegionData("rg_s4_transporter", {
                                    ItemNames.code_s4_tomb_trap_b: 1,
                                    }),
    "rg_s4_ship_1":             RegionData("rg_s4_transporter", {
                                    ItemNames.code_s4_ship: 1,
                                    ItemNames.s4_lighter: 1,
                                    }),
    "rg_s4_ship_2":             RegionData("rg_s4_ship_1", {
                                    ItemNames.s4_screwdriver: 1,
                                    ItemNames.s4_knife: 1,
                                    ItemNames.s4_lighter: 1,
                                    }),
    "rg_s4_ship_3":             RegionData("rg_s4_ship_2", {
                                    ItemNames.s4_turbine: 1,
                                    }),
    "rg_s4_golden_statue":      RegionData("rg_s4_transporter", {
                                    ItemNames.code_s4_golden_statue: 1,
                                    }),
    "rg_s4_end":                RegionData("rg_s4_golden_statue", {
                                    ItemNames.s4_arm: 1,
                                    ItemNames.s4_sceptre: 1,
                                    }),
    "rg_s4_monolith_4":         RegionData("rg_s4_basement_section", { # weird exception since entrance isn't technically from basement section, but you need to go there anyway
                                    ItemNames.s4_secret: 5,
                                    }, 3, True),
    "rg_s4_monolith_5":         RegionData("rg_s4_ancient_section", {
                                    ItemNames.s4_secret: 5,
                                    }, 6, True),
}

ch_to_reg_table: dict = {
"s0": s0_region_table,
"s1": s1_region_table,
"s2": s2_region_table,
"s4": s4_region_table,
}