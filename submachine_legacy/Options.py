from dataclasses import dataclass

from Options import Choice, Toggle, OptionSet, PerGameCommonOptions

class EnabledChapters(OptionSet):
    """
    Which chapters are included in the multiworld
    """
    display_name = "Enabled Chapters"
    default = {"s0", "s1", "s2", "s4"}
    valid_keys = {"s0", "s1", "s2", "s4"}

class GoalChapters(OptionSet):
    """
    Which chapters endings are needed to goal
    """
    display_name = "Goal Chapters"
    default = {"s0", "s1", "s2", "s4"}
    valid_keys = {"s0", "s1", "s2", "s4"}

@dataclass
class SubLegacyOptions(PerGameCommonOptions):
    enabled_chapters: EnabledChapters
    goal_chapters: GoalChapters