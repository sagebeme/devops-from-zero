"""Day 15: Again and Again."""


def test_price_tags(box):
    assert box.script("0-price_tags.sh", "bread", "brown sugar").check().lines == ["Tag: bread", "Tag: brown sugar"]
    assert box.script("0-price_tags.sh").check().out == ""


def test_rename_photos(box):
    box.script("1-rename_photos.sh").check()
    names = ["front door.jpg", "jpeg-notes.txt", "logo.png", "shop.jpg"]
    assert box.run("ls -1 photos").check().lines == names
    again = box.script("1-rename_photos.sh").check()
    assert again.err == "", "with nothing to rename, it should be silent"
    assert box.run("ls -1 photos").check().lines == names


def test_stock_value(box):
    assert box.script("2-stock_value.sh").check().lines == ["sugar: 1800", "milk 500ml: 2400", "soap: 315", "Total: 4515"]


def test_wait_for(box):
    box.run("(sleep 1; touch 'parcel one') > /dev/null 2>&1 &").check()
    assert box.script("3-wait_for.sh", "parcel one", "20").check().out == "ready\n"
    result = box.script("3-wait_for.sh", "never", "2")
    assert (result.out, result.code) == ("gave up\n", 1)


def test_kata_dozens(box):
    assert box.script("kata.sh", "60").check().lines == [f"{i} x 60 = {i * 60}" for i in range(1, 13)]
