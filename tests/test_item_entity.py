import pytest

from src.domain.entities.item import Item


def test_item_has_correct_attributes():
    item = Item(id= 1, name="Chair", description= "one chair", price= 2300 )
    assert item.id == 1
    assert item.name == "Chair"
    assert item.description == "one chair"
    assert item.price == 2300

def test_validate_negative_price():
    with pytest.raises(ValueError):
        Item(id= 1, name="Chair", description= "one chair", price= -1.0 )
