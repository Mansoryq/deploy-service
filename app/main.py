from fastapi import FastAPI, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session
from . import models, schemas, database, docker_manager, git_manager, auth
import os
import shutil
import time

app = FastAPI()

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/deploy", response_model=schemas.ProjectResponse)
def deploy_project(
    project: schemas.ProjectCreate,
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db)
):
    repo_directory = f"storage/repos/{auth.generate_random_string()}"
    os.makedirs(repo_directory, exist_ok=True)

    git_manager.clone_repo(project.git_url, repo_directory)

    image_name = f"app-{auth.generate_random_string()}:{int(time.time())}"

    if not docker_manager.build_image(repo_directory, image_name):
        raise HTTPException(status_code=500, detail="Failed to build image")

    container_id = docker_manager.run_container(image_name, project.port)
    if not container_id:
        raise HTTPException(status_code=500, detail="Failed to run container")

    new_project = models.Project(
        name=os.path.basename(project.git_url),
        git_url=project.git_url,
        docker_image=image_name,
        container_id=container_id,
        port=project.port,
        status="running",
        owner_id=current_user.id
    )
    db.add(new_project)
    db.commit()
    db.refresh(new_project)

    shutil.rmtree(repo_directory)
    return new_project

@app.get("/projects")
def list_projects(
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db)
):
    projects = db.query(models.Project).filter(models.Project.owner_id == current_user.id).all()
    return projects

@app.delete("/project/{project_id}")
def stop_and_delete_project(
    project_id: int,
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db)
):
    project = db.query(models.Project).filter(
        models.Project.id == project_id,
        models.Project.owner_id == current_user.id
    ).first()

    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    if project.container_id:
        docker_manager.stop_container(project.container_id)

    db.delete(project)
    db.commit()
    return {"message": "Project deleted successfully"}