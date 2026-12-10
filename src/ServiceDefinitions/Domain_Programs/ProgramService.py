import typing
import uuid

from sqlalchemy import select

import sqlalchemy
from uoishelpers.dataloaders.IDLoader import IDLoader

from src.DBDefinitions import ProgramModel
from src.ServiceDefinitions.BaseService import BaseService, ServiceExceptionWithCode
from src.ServiceDefinitions.ServiceContext import ServiceContext


class ProgramService(BaseService[IDLoader[ProgramModel]]):
    @classmethod
    async def getLoader(cls, ctx: ServiceContext) -> IDLoader[ProgramModel]:
        result = ctx.loaders.ProgramModel
        print(f"ProgramService.getLoader called, returning loader: {result}", flush=True)
        return result

    @classmethod
    async def GetByProvider(cls, ctx: ServiceContext, provider_id):
        # vrátí všechny programy vybraného poskytovatele.
        loader = await cls.getLoader(ctx)
        return await loader.filter_by(provider_id=provider_id)