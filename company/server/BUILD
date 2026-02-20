python_sources(
    name="sources",
)

# Environment here is actually the same docker as //docker/python:base
# but docker_environment cannot refer to pants build targets so it has
# to go through the registry
pex_binary(name="pex", entry_point="main.py", environment="python")

docker_image(
    name="docker",
    build_platform=env("BUILD_PLATFORM"),
)
