from typing import Dict, List, NamedTuple

from BaseClasses import Region
from . import ItemNames

class SubLegacyRegion(Region):
    game = "Submachine Legacy"

class RegionData(NamedTuple):
    parent: str
    rule: dict
    layer: int = 0

region_table: Dict[str, RegionData] = {
# s1 regions
    "rg_s1_intro":              RegionData("Menu", {}),
    "rg_s1_main":               RegionData("rg_s1_intro", {
                                    ItemNames.s1_lever_wheel: 1}),
    "rg_s1_end":                RegionData("rg_s1_main", {
                                    ItemNames.s1_tile_a: 1,
                                    ItemNames.s1_tile_b: 1,
                                    ItemNames.s1_tile_c: 1,
                                    ItemNames.s1_tile_d: 1}),
    "rg_s1_monolith":           RegionData("rg_s1_main", {
                                    ItemNames.s1_secret: 1}, 5),

# s0 regions
    "rg_s0_outside":            RegionData("Menu", {}),
    "rg_s0_inside_1":           RegionData("rg_s0_outside", {
                                    ItemNames.s0_tongue_1: 1,
                                    ItemNames.s0_tongue_2: 1}),
    "rg_s0_inside_2":           RegionData("rg_s0_inside_1", {
                                    ItemNames.s0_lighter: 1}),
    "rg_s0_monolith":           RegionData("rg_s0_inside_2", {
                                    ItemNames.s0_plate: 1,
                                    ItemNames.s0_key_1: 1,
                                    ItemNames.s0_key_2: 1,
                                    ItemNames.s0_key_3: 1}),

# s2 regions
    "rg_s2_bottom":              RegionData("Menu", {}),
    "rg_s2_1st_floor":           RegionData("rg_s2_bottom", {
                                    ItemNames.s2_energy_crystal: 1,
                                    ItemNames.s2_cog: 1}),
    "rg_s2_2nd_floor":           RegionData("rg_s2_1st_floor", {
                                    ItemNames.s2_key_1: 1}),
    "rg_s2_bathroom":            RegionData("rg_s2_1st_floor", {
                                    ItemNames.s2_key_2: 1}),
    "rg_s2_digout":              RegionData("rg_s2_1st_floor", {
                                    ItemNames.s2_key_3: 1}),
    "rg_s2_sewer":               RegionData("rg_s2_1st_floor", {
                                    ItemNames.s2_key_4: 1}),
    "rg_s2_top":                 RegionData("rg_s2_1st_floor", {
                                    ItemNames.s2_handle: 1,
                                    ItemNames.s2_relay: 1}),
    "rg_s2_end":                 RegionData("rg_s2_top", {
                                    ItemNames.s2_fuse: 1,
                                    ItemNames.s2_coil_1: 1,
                                    ItemNames.s2_coil_2: 1,
                                    ItemNames.s2_id_card: 1}),
    "rg_s2_monolith":           RegionData("rg_s2_digout", {
                                    ItemNames.s2_secret: 10}, 4),
}