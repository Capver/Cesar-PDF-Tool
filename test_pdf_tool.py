import pdf_tool, pytest

def test_extract():
    with pytest.raises(SystemExit):
        pdf_tool.extract("cat", 2, "output")
    with pytest.raises(SystemExit):
        pdf_tool.extract("somatosensory.pdf", 0, "output.pdf")
    with pytest.raises(SystemExit):
        pdf_tool.extract("somatosensory.pdf", "hey", "output.pdf")
    with pytest.raises(SystemExit):
        pdf_tool.extract("somatosensory.pdf", 50, "output.pdf")
    with pytest.raises(SystemExit):
        pdf_tool.extract("somatosensory.pdf", "2-12", "output.pdf")
    with pytest.raises(SystemExit):
        pdf_tool.extract("Financial.xlsx", 1, "output")
    with pytest.raises(SystemExit):
        pdf_tool.extract("somatosensory.pdf", "3-2", "output.pdf")


def test_slice():
    with pytest.raises(SystemExit):
        pdf_tool.slice("cat", 2, "output")
    with pytest.raises(SystemExit):
        pdf_tool.slice("somatosensory.pdf", 0, "output.pdf")
    with pytest.raises(SystemExit):
        pdf_tool.slice("somatosensory.pdf", "hey", "output.pdf")
    with pytest.raises(SystemExit):
        pdf_tool.slice("somatosensory.pdf", -1, "output.pdf")
    with pytest.raises(SystemExit):
        pdf_tool.slice("shirtificate.png", 1, "output")


def test_insert():
    with pytest.raises(SystemExit):
        pdf_tool.insert("cat", "somatosensory.pdf", 2, "output")
    with pytest.raises(SystemExit):
        pdf_tool.insert("somatosensory.pdf", "hi", 2, "output")
    with pytest.raises(SystemExit):
        pdf_tool.insert("somatosensory.pdf", "jharvard.pdf", -1, "output")
    with pytest.raises(SystemExit):
        pdf_tool.insert("somatosensory.pdf", "jharvard.pdf", "1-3", "output")
    with pytest.raises(SystemExit):
        pdf_tool.insert("somatosensory.pdf", "jharvard.pdf", "hey", "output")
    with pytest.raises(SystemExit):
        pdf_tool.insert("shirtificate.png", "Financial.xlsx", 1, "output")


def test_join():
    with pytest.raises(SystemExit):
        pdf_tool.join("output", "dog", "cat")
    with pytest.raises(SystemExit):
        pdf_tool.join("output", "Financial.xlsx", "shirtificate.png")




