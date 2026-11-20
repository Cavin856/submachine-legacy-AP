from dataclasses import dataclass

from Options import Choice, Toggle, OptionSet, PerGameCommonOptions

class EnabledChapters(OptionSet):
    """
    Which chapters are included in the multiworld
    Placeholder option, the values here do nothing yet
    """
    display_name = "Enabled Chapters"
    default = {"s0", "s1", "s2"}
    valid_keys = {"s0", "s1", "s2"}

@dataclass
class SubLegacyOptions(PerGameCommonOptions):
    enabled_chapters: EnabledChapters