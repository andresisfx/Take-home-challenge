from abc import ABC, abstractmethod


class ItemRepository(ABC):
    @abstractmethod
    def get_all(self): ...

    @abstractmethod
    def get_by_id(self): ...

    @abstractmethod
    def create(self): ...

    @abstractmethod
    def update(self): ...

    @abstractmethod
    def delete(self): ...