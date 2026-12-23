def greeting(name):

    if not name:
        raise ValueError("Name cannot be empty or None")
    print(f"Hello, {name}!.")

greeting("kola")
