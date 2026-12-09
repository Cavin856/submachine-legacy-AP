import importlib, math
from typing import Dict, List
from BaseClasses import Region, Item, MultiWorld, CollectionState, ItemClassification
from Options import OptionError
from worlds.AutoWorld import WebWorld, World

from .Items import SubLegacyItem, ch_to_item_table, full_item_table, item_id_table
from .Locations import SubLegacyLocation, ch_to_loc_table, location_id_table
from .Regions import SubLegacyRegion, ch_to_reg_table
from .Options import SubLegacyOptions
from . import ItemNames, LocationNames

class SubLegacyWebWorld(WebWorld):
    theme = "stone"

class SubLegacyWorld(World):

    #Class Data
    game = "Submachine Legacy"
    web = SubLegacyWebWorld()
    options_dataclass = SubLegacyOptions
    options: SubLegacyOptions
    item_name_to_id = item_id_table
    location_name_to_id = location_id_table
    
    def __init__(self, multiworld: MultiWorld, player: int):
        super().__init__(multiworld, player)

    def collect(self, state: "CollectionState", item: "Item") -> bool:
        change = super().collect(state, item)
        return change

    def remove(self, state: "CollectionState", item: "Item") -> bool:
        change = super().remove(state, item)
        return change

    def generate_early(self):
        for goal in self.options.goal_chapters:
            if goal not in self.options.enabled_chapters:
                raise OptionError(f"{goal} is goal chapter but not enabled")
    
    
    def create_item(self, item_name: str) -> SubLegacyItem:
        item_data = full_item_table.get(item_name)
        match item_data.type:
            case "secret":
                if True: #if monoliths are false
                    classification = ItemClassification.filler
                else:
                    classification = ItemClassification.progression
            case "note":
                classification = ItemClassification.filler
            case "lore":
                classification = ItemClassification.filler
            case _:
                classification = ItemClassification.progression
        return SubLegacyItem(name = item_name, classification = classification, code = item_data.item_id, player = self.player)

    def create_items(self) -> None:
        item_pool: list[SubLegacyItem] = []
        for chapter in self.options.enabled_chapters:
            item_table = ch_to_item_table[chapter]
            for item_name, item_data in item_table.items():
                i = 0
                while i < item_data.quantity:
                    item = self.create_item(item_name)
                    if item_data.type == "code":
                        self.multiworld.push_precollected(item)
                    else:
                        item_pool.append(item)
                    i += 1
                # need to factor in starting inventory: if name not in self.options.start_inventory or something
                # need to track filler items, etc
        
        # filler, monoliths, etc
        
        self.multiworld.itempool += item_pool
        
    def create_regions(self) -> None:
        self.multiworld.regions.append(Region("Menu", self.player, self.multiworld))
        reg_pool: dict = {}
        for chapter in self.options.enabled_chapters:
            reg_table = ch_to_reg_table[chapter]
            for reg, reg_data in reg_table.items():
                if reg_data.monolith == True: # and if options.enable_monoliths = False
                    continue
                reg_pool.update({reg: reg_data})
        
        for reg_name in reg_pool:
            self.multiworld.regions.append(Region(reg_name, self.player, self.multiworld))
            #print(reg_name)
        
        for reg_name, reg_data in reg_pool.items():
            child = self.multiworld.get_region(reg_name, self.player)
            parent = self.multiworld.get_region(reg_data.parent, self.player)
            rule = lambda state, r = reg_data.rule: state.has_all_counts(r, self.player)
            if reg_data.rule == {}:
                rule = None
            parent.connect(child, rule = rule)
        
        for chapter in self.options.enabled_chapters:
            loc_table = ch_to_loc_table[chapter]
            for loc_name, loc_data in loc_table.items():
                region = self.multiworld.get_region(loc_data.region, self.player)
                region.add_locations({loc_name: loc_data.loc_id}, SubLegacyLocation)
    
    
    def set_rules(self) -> None:
        from .Rules import set_rules
        set_rules(self)
        #self.multiworld.local_early_items[self.player][ItemNames.s1_lever_wheel] = 1
        #print(self.multiworld.get_locations(self.player))
        #print(self.multiworld.itempool)

    def fill_slot_data(self):
        return {
            "enabled_chapters": self.options.enabled_chapters.value,
            "goal_chapters": self.options.goal_chapters.value,
        }