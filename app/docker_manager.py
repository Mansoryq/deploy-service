import docker
import os
from .utils import generate_random_string

client = docker.from_env()

def build_image(repo_path: str, image_name: str):
    try:
        client.images.build(path=repo_path, tag=image_name, rm=True)
        return True
    except Exception as e:
        print(f"Build error: {e}")
        return False

def run_container(image_name: str, port: int):
    try:
        container = client.containers.run(
            image=image_name,
            ports={'8000/tcp': port},
            detach=True,
            remove=True
        )
        return container.id
    except Exception as e:
        print(f"Run error: {e}")
        return None

def stop_container(container_id: str):
    try:
        container = client.containers.get(container_id)
        container.stop()
    except Exception as e:
        print(f"Stop error: {e}")