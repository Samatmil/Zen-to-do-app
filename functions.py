FILEPATH = "todos.txt"
def get_todos(filepath=FILEPATH):
    """get todos items from a local file"""
    with open(filepath, "r") as file_local:
        todos_local = file_local.readlines()
        return todos_local


def write_todos (todos_arg, filepath=FILEPATH):
    """ writes todos items to a local file"""
    with open(filepath, "w") as file:
        file.writelines(todos_arg)