from ninja import ModelSchema

from .models import Compound, CompoundDescription, Project, ProjectDescription


class ProjectIn(ModelSchema):
    class Meta:
        model = Project
        fields = [
            'name',
            'deleted_at',
        ]


class ProjectOut(ModelSchema):
    class Meta:
        model = Project
        fields = [
            'name',
            'created_at',
            'updated_at',
            'deleted_at',
        ]


class ProjectDescriptionIn(ModelSchema):
    class Meta:
        model = ProjectDescription
        fields = [
            'project',
            'body',
            'deleted_at',
        ]


class ProjectDescriptionOut(ModelSchema):
    class Meta:
        model = ProjectDescription
        fields = [
            'project',
            'body',
            'created_at',
            'updated_at',
            'deleted_at',
        ]


class CompoundIn(ModelSchema):
    class Meta:
        model = Compound
        fields = [
            'name',
            'project',
            'deleted_at',
        ]


class CompoundOut(ModelSchema):
    class Meta:
        model = Compound
        fields = [
            'name',
            'project',
            'created_at',
            'updated_at',
            'deleted_at',
        ]


class CompoundDescriptionIn(ModelSchema):
    class Meta:
        model = CompoundDescription
        fields = [
            'compound',
            'body',
            'deleted_at',
        ]


class CompoundDescriptionOut(ModelSchema):
    class Meta:
        model = CompoundDescription
        fields = [
            'compound',
            'body',
            'created_at',
            'updated_at',
            'deleted_at',
        ]
