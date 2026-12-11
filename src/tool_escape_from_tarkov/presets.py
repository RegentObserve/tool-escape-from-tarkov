"""Named sample presets. Values are examples for the write-up."""

PRESETS = {
    'Extract Radar': 'Escape From Tarkov entry called Extract Radar.',
    'Ammo Notes': 'Preset Ammo Notes on the Escape From Tarkov page.',
    'Loot ESP': 'Preset Loot ESP on the Escape From Tarkov page. Mark tzsu.',
}


def names():
    return list(PRESETS)


def get(name):
    return PRESETS[name]
# 3nsz-7eac
