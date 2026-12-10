import strawberry
from src.GraphTypeDefinitions.Domain_Events import Query_Domain_Events
from src.GraphTypeDefinitions.Domain_Programs import Query_Domain_Programs


@strawberry.type(description='Root query')
class Query(Query_Domain_Events, Query_Domain_Programs):
    pass
