from fastapi import FastAPI, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session
from . import models, schemas, database, docker_manager, git_manager, auth, utils
import os
import shutil
import time

app = FastAPI()


@app.on_event("startup")
def startup_event():
    models.Base.metadata.create_all(bind=database.engine)


@app.post("/register", response_model=auth.UserResponse)
def register_user(user: auth.UserCreate, db: Session = Depends(database.get_db)):
    existing_user = db.query(models.User).filter(models.User.username == user.username).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Username already registered")
    
    hashed_password = auth.get_password_hash(user.password)
    db_user = models.User(username=user.username, hashed_password=hashed_password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


@app.post("/login")
def login_user(user_credentials: auth.UserLogin, db: Session = Depends(database.get_db)):
    user = auth.authenticate_user(db, user_credentials.username, user_credentials.password)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    
    access_token = auth.create_access_token(data={"sub": user.username})
    return {"access_token": access_token, "token_type": "bearer"}

@app.post("/deploy", response_model=schemas.ProjectResponse)
def deploy_project(
    project: schemas.ProjectCreate,
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(database.get_db)
):
    repo_directory = f"storage/repos/{utils.generate_random_string()}"
    os.makedirs(repo_directory, exist_ok=True)

    git_manager.clone_repo(project.git_url, repo_directory)

    image_name = f"app-{utils.generate_random_string()}:{int(time.time())}"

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
    db: Session = Depends(database.get_db)
):
    projects = db.query(models.Project).filter(models.Project.owner_id == current_user.id).all()
    return projects

@app.delete("/project/{project_id}")
def stop_and_delete_project(
    project_id: int,
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(database.get_db)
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