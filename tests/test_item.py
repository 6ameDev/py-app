from py_app.models.item import Item


def test_item_gen_id():
    item = Item(name="Test Item", price=10.0)
    assert item.id is None
    item.gen_id()
    assert item.id is not None
    assert len(item.id) > 0


def test_item_name_trimming():
    item = Item(name="  Test Item  ", price=10.0)
    assert item.name == "Test Item"
