# Requires the base image to be published first
docker_environment(
    name="python",
    platform=env("ENVIRONMENT_PLATFORM"),
    image=env("DOCKER_REGISTRY_ADDRESS")
    + "/"
    + env("CLOUDSDK_CORE_PROJECT")
    + "/docker/python",
)