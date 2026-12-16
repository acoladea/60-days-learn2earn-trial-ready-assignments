"Introducing bug and fixing it after failed test"

def incorrect_transform_name(name: str) -> str | None:
    if name == "":
        return None
    return name.capitalize()

def correct_transform_name(name: str) -> str | None:
    if name.strip() == "":
        return None
    return name.strip().capitalize()
