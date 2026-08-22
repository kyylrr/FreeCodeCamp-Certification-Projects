def add_setting(setting_dict, kvp):
    key_value = (kvp[0].lower(),kvp[1].lower())
    if key_value[0] in setting_dict:
        return f"Setting '{key_value[0]}' already exists! Cannot add a new setting with this name."
    else:
        setting_dict[key_value[0]] = (key_value[1])
        return f"Setting '{key_value[0]}' added with value '{key_value[1]}' successfully!"


def update_setting(setting_dict, kvp):
    key_value = (kvp[0].lower(),kvp[1].lower())
    if key_value[0] in setting_dict:
        setting_dict[key_value[0]] = key_value[1]
        return f"Setting '{key_value[0]}' updated to '{key_value[1]}' successfully!"
    else:
        return f"Setting '{key_value[0]}' does not exist! Cannot update a non-existing setting."


def delete_setting(setting_dict, key):
    key_l = key.lower()
    if key_l in setting_dict:
        setting_dict.pop(key_l)
        return f"Setting '{key_l}' deleted successfully!"
    else:
        return 'Setting not found!'


def view_settings(setting_dict):
    if not setting_dict:
        return 'No settings available.'
    else:
        lines = [f'{key.capitalize()}: {val}' for key, val in setting_dict.items()]
        return 'Current User Settings:\n' + '\n'.join(lines)+'\n'


test_settings = {
    'Theme': 'dark',
    'Notifications': 'enabled',
    'Volume': 'high',




}


print(view_settings(test_settings))



