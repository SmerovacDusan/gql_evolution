import strawberry

from .CallsGQLModel import (
    CallGQLModel,
    CallQuery,
    CallMutation,
)

from .ProgramsGQLModel import (
    ProgramGQLModel,
    ProgramQuery,
    ProgramMutation,
)


@strawberry.interface(description="Program domain queries")
class Query_Domain_Programs(ProgramQuery, CallQuery):
    pass


@strawberry.interface(description="Program domain mutations")
class Mutation_Domain_Programs(ProgramMutation, CallMutation):
    pass


__all__ = [
    "CallGQLModel",
    "CallQuery",
    "CallMutation",
    "ProgramGQLModel",
    "ProgramQuery",
    "ProgramMutation",
    "Query_Domain_Programs",
    "Mutation_Domain_Programs",
]