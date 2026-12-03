from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path
from typing import ClassVar, Literal

from app.core.models import (
    DataBundle,
    Item,
    ItemKind,
    OptimizeMode,
    Problem,
    Profile,
    Requirement,
    Solution,
)


class NotFoundError(KeyError):
    pass




class Repository(ABC):

    @abstractmethod
    def list_requirements(self) -> list[Requirement]: ...

    @abstractmethod
    def get_requirement(self, req_id: str) -> Requirement:
        pass

    @abstractmethod
    def upsert_requirement(self, req: Requirement) -> None:
        pass

    @abstractmethod
    def delete_requirement(self, req_id: str) -> None:
        pass

    @abstractmethod
    def list_items(self, kind: ItemKind | None = None) -> list[Item]:
        pass

    @abstractmethod
    def get_item(self, item_id: str) -> Item: ...

    @abstractmethod
    def upsert_item(self, item: Item) -> None: ...

    @abstractmethod
    def delete_item(self, item_id: str) -> None: ...

    def set_item_price(self, item_id: str, value: float | None) -> None:
        item = self.get_item(item_id)
        self.upsert_item(item.model_copy(update={"catalog_price": value}))

    @abstractmethod
    def replace_item_coverage(
        self, item_id: str, expected: list[str], covers: list[str]
    ) -> Item | None:
        pass

    @abstractmethod
    def list_profiles(self) -> list[Profile]: ...

    @abstractmethod
    def get_profile(self, profile_id: str) -> Profile: ...

    @abstractmethod
    def upsert_profile(self, profile: Profile) -> None: ...

    @abstractmethod
    def delete_profile(self, profile_id: str) -> None: ...

    @abstractmethod
    def import_bundle(self, bundle: DataBundle) -> int:
        pass

    @abstractmethod
    def export_bundle(self) -> DataBundle:
        pass

    @abstractmethod
    def uncovered_requirements(self) -> list[Requirement]:
        pass




class Importer(ABC):

    name: ClassVar[str]

    title: ClassVar[str]

    target: ClassVar[Literal["requirements", "items", "profiles", "bundle"]]

    extensions: ClassVar[tuple[str, ...]] = ()

    @abstractmethod
    def parse(self, path: Path) -> tuple[DataBundle, list[str]]:
        pass




class Optimizer(ABC):

    name: ClassVar[str]

    title: ClassVar[str]
    exact: ClassVar[bool]

    description: ClassVar[str] = ""
    supports_pareto: ClassVar[bool] = False
    supported_modes: ClassVar[tuple[OptimizeMode, ...]] = ("min_cost", "max_coverage")

    @abstractmethod
    def solve(
        self, problem: Problem, mode: OptimizeMode = "min_cost", budget: float | None = None
    ) -> Solution:
        pass

    def pareto(self, problem: Problem) -> list[Solution]:
        raise NotImplementedError
