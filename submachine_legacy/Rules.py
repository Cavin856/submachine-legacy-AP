from typing import Dict, List

from BaseClasses import CollectionState
from ..generic.Rules import set_rule, forbid_item, add_rule

from . import SubLegacyWorld
from .Locations import ch_to_loc_table
from . import ItemNames, LocationNames

def can_reach_regions(world: SubLegacyWorld, state: CollectionState, region_list) -> bool:
    for region in region_list:
        #print(region_list)
        if not state.can_reach_region(region, world.player):
            return False
    return True
        
def set_rules(world: SubLegacyWorld):
    goal_regions = []
    for goal in world.options.goal_chapters:
        goal_regions.append(f"rg_{goal}_end")
    print(goal_regions)
    world.multiworld.completion_condition[world.player] = lambda state: can_reach_regions(world, state, goal_regions)
    for chapter in world.options.enabled_chapters:
        loc_table = ch_to_loc_table[chapter]
        for loc in loc_table:
            loc_data = loc_table.get(loc)
            #print(loc_data.rule)
            if True: # if standard rando
                set_rule(world.multiworld.get_location(loc, world.player),
                    lambda state, l = loc, r = loc_data.rule, e = loc_data.extra_regions: state.has_all_counts(r, world.player)
                        and can_reach_regions(world, state, e)) # does player need to be defined local to the lambda too?