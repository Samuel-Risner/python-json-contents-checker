CUR_VERSION = "1.0.1"
NEXT_VERSION = "1.0.2"

def update_version_py_version_updater():
    with open("version_updater.py", "r") as d:
        content = d.read()

    content = content.replace(f'CUR_VERSION = "{CUR_VERSION}"', f'CUR_VERSION = "{NEXT_VERSION}"')

    with open("version_updater.py", "w") as d:
        d.write(content)

def update_pyproject_toml():
    with open("pyproject.toml", "r") as d:
        content = d.read()

    content = content.replace(f'version = "{CUR_VERSION}"', f'version = "{NEXT_VERSION}"')

    with open("pyproject.toml", "w") as d:
        d.write(content)

if __name__ == "__main__":
    update_version_py_version_updater()
    update_pyproject_toml()

    print("Please change the variable 'NEXT_VERSION' in 'version_updater.py' to the next release version")