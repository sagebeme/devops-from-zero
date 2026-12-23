"""Day 16: Stop When It Breaks."""


def test_stop(box):
    box.run("mkdir empty-me precious && touch empty-me/x precious/y").check()
    result = box.run("cd precious && bash /work/0-stop.sh /no/such/folder")
    assert result.code != 0
    assert "Emptied" not in result.out
    assert box.run("ls precious").out == "y\n", "the script emptied the wrong folder!"
    box.script("0-stop.sh", "/home/amina/empty-me").check()
    assert box.run("ls empty-me").out == ""


def test_log_and_die(box):
    result = box.run("source /work/1-log.sh; log two words; echo still here")
    assert (result.out, result.err) == ("still here\n", "[INFO] two words\n")
    result = box.run("source /work/1-log.sh; die no more sugar; echo still here")
    assert (result.out, result.err, result.code) == ("", "[ERROR] no more sugar\n", 1)


def test_publish(box):
    box.script("2-publish.sh", "new.html", "live.html").check()
    assert box.run("cat live.html").out == "<html>new</html>\n"
    for bad in ("broken.html", "missing.html"):
        assert box.script("2-publish.sh", bad, "live.html").code != 0
        assert box.run("cat live.html").out == "<html>new</html>\n", "a bad page must leave the live one alone"
    assert box.run("ls | grep -c live").out == "1\n", "leave nothing behind next to the live page"


def test_publish_swaps_instead_of_overwriting(box):
    before = box.run("stat -c %i live.html").out
    box.script("2-publish.sh", "new.html", "live.html").check()
    assert box.run("stat -c %i live.html").out != before, "cp wrote over the live file; use another name, then mv"


def test_count_types(box):
    assert box.script("3-count_types.sh", "good.tar.gz").check().out.strip() == "3"
    assert box.script("3-count_types.sh", "bad.tar.gz").code != 0
    assert box.run("ls /tmp").out == "", "the temporary folder is still there"


def test_kata_try_again(box):
    box.run("cat > third-time <<'E'\necho x >> tries\n[ $(wc -l < tries) -ge 3 ]\nE").check()
    box.script("kata.sh", "bash", "third-time").check()
    assert box.run("wc -l < tries").out.strip() == "3", "stop as soon as it works"
    box.run("printf 'echo x >> fails\\nexit 7\\n' > never").check()
    assert box.script("kata.sh", "bash", "never").code == 7
    assert box.run("wc -l < fails").out.strip() == "5"
