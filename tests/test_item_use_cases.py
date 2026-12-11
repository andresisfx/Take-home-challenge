from unittest.mock import MagicMock

import pytest

from src.application.use_cases.items import (
    CreateItemUseCase,
    GetItemByIdUseCase,
)
from src.domain.entities.item import Item


def test_create_item_returns_created_item():
    mock_repo = MagicMock()
    fake_item = Item(id=1, name="chair", description= "beautiful chair", price = 100.0)
    mock_repo.create.return_value = fake_item
    
    use_case = CreateItemUseCase(mock_repo)
    result = use_case.execute(fake_item)

    assert result.id == 1
    assert result.name == "chair"
    assert result.description =="beautiful chair"
    assert result.price == 100.0

def test_get_item_by_id_returns_item():
    mock_repo = MagicMock()
    fake_item = Item(id=1, name="chair", description= "beautiful chair", price = 100.0)
    mock_repo.get_by_id.return_value = fake_item

    use_case = GetItemByIdUseCase(mock_repo)
    result = use_case.execute(1)

    assert result.id == 1
    assert result.name == "chair"
    assert result.description =="beautiful chair"
    assert result.price == 100.0

    mock_repo.get_by_id.assert_called_once_with(1)

def test_create_item_raises_when_not_found():
    mock_repo = MagicMock()
    mock_repo.get_by_id.side_effect = ValueError("Item not found")

    use_case = GetItemByIdUseCase(mock_repo)

    with pytest.raises(ValueError):
        use_case.execute(1)

  

