from django.shortcuts import get_object_or_404
from ninja import Router, Status

from .models import Compound, CompoundDescription, Project, ProjectDescription
from .schemas import (
    CompoundDescriptionIn,
    CompoundDescriptionOut,
    CompoundIn,
    CompoundOut,
    ProjectDescriptionIn,
    ProjectDescriptionOut,
    ProjectIn,
    ProjectOut,
)

router = Router(tags=['chem'])


@router.get('/projects', response=list[ProjectOut])
def list_projects(request):
    return Project.objects.all()


@router.get('/projects/{project_name}', response=ProjectOut)
def get_project(request, project_name: str):
    return get_object_or_404(Project, name=project_name)


@router.post('/projects', response={201: ProjectOut})
def create_project(request, payload: ProjectIn):
    return Status(201, Project.objects.create(**payload.dict()))


@router.put('/projects/{project_name}', response=ProjectOut)
def update_project(request, project_name: str, payload: ProjectIn):
    project = get_object_or_404(Project, name=project_name)
    for attr, value in payload.dict().items():
        setattr(project, attr, value)
    project.save()
    return project


@router.delete('/projects/{project_name}', response={204: None})
def delete_project(request, project_name: str):
    project = get_object_or_404(Project, name=project_name)
    project.delete()
    return Status(204, None)


@router.get('/projects/{project_name}/description', response=ProjectDescriptionOut)
def get_project_description(request, project_name: str):
    project = get_object_or_404(Project, name=project_name)
    return get_object_or_404(ProjectDescription, project=project)


@router.post('/projects/{project_name}/description', response={201: ProjectDescriptionOut})
def create_project_description(request, project_name: str, payload: ProjectDescriptionIn):
    project = get_object_or_404(Project, name=project_name)
    return Status(201, ProjectDescription.objects.create(project=project, **payload.dict()))


@router.put('/projects/{project_name}/description', response=ProjectDescriptionOut)
def update_project_description(request, project_name: str, payload: ProjectDescriptionIn):
    project = get_object_or_404(Project, name=project_name)
    description = get_object_or_404(ProjectDescription, project=project)
    for attr, value in payload.dict().items():
        setattr(description, attr, value)
    description.save()
    return description


@router.delete('/projects/{project_name}/description', response={204: None})
def delete_project_description(request, project_name: str):
    project = get_object_or_404(Project, name=project_name)
    description = get_object_or_404(ProjectDescription, project=project)
    description.delete()
    return Status(204, None)


@router.get('/projects/{project_name}/compounds', response=list[CompoundOut])
def list_compounds(request, project_name: str):
    project = get_object_or_404(Project, name=project_name)
    return Compound.objects.filter(project=project)


@router.get('/projects/{project_name}/compounds/{compound_name}', response=CompoundOut)
def get_compound(request, project_name: str, compound_name: str):
    project = get_object_or_404(Project, name=project_name)
    return get_object_or_404(Compound, project=project, name=compound_name)


@router.post('/projects/{project_name}/compounds', response={201: CompoundOut})
def create_compound(request, project_name: str, payload: CompoundIn):
    project = get_object_or_404(Project, name=project_name)
    return Status(201, Compound.objects.create(project=project, **payload.dict()))


@router.put('/projects/{project_name}/compounds/{compound_name}', response=CompoundOut)
def update_compound(request, project_name: str, compound_name: str, payload: CompoundIn):
    project = get_object_or_404(Project, name=project_name)
    compound = get_object_or_404(Compound, project=project, name=compound_name)
    for attr, value in payload.dict().items():
        setattr(compound, attr, value)
    compound.save()
    return compound


@router.delete('/projects/{project_name}/compounds/{compound_name}', response={204: None})
def delete_compound(request, project_name: str, compound_name: str):
    project = get_object_or_404(Project, name=project_name)
    compound = get_object_or_404(Compound, project=project, name=compound_name)
    compound.delete()
    return Status(204, None)


@router.get('/projects/{project_name}/compounds/{compound_name}/description', response=CompoundDescriptionOut)
def get_compound_description(request, project_name: str, compound_name: str):
    project = get_object_or_404(Project, name=project_name)
    compound = get_object_or_404(Compound, project=project, name=compound_name)
    return get_object_or_404(CompoundDescription, compound=compound)


@router.post('/projects/{project_name}/compounds/{compound_name}/description', response={201: CompoundDescriptionOut})
def create_compound_description(request, project_name: str, compound_name: str, payload: CompoundDescriptionIn):
    project = get_object_or_404(Project, name=project_name)
    compound = get_object_or_404(Compound, project=project, name=compound_name)
    return Status(201, CompoundDescription.objects.create(compound=compound, **payload.dict()))


@router.put('/projects/{project_name}/compounds/{compound_name}/description', response=CompoundDescriptionOut)
def update_compound_description(request, project_name: str, compound_name: str, payload: CompoundDescriptionIn):
    project = get_object_or_404(Project, name=project_name)
    compound = get_object_or_404(Compound, project=project, name=compound_name)
    description = get_object_or_404(CompoundDescription, compound=compound)
    for attr, value in payload.dict().items():
        setattr(description, attr, value)
    description.save()
    return description


@router.delete('/projects/{project_name}/compounds/{compound_name}/description', response={204: None})
def delete_compound_description(request, project_name: str, compound_name: str):
    project = get_object_or_404(Project, name=project_name)
    compound = get_object_or_404(Compound, project=project, name=compound_name)
    description = get_object_or_404(CompoundDescription, compound=compound)
    description.delete()
    return Status(204, None)
