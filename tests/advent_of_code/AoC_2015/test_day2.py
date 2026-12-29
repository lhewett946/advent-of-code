import pytest
from advent_of_code.AoC_2015 import day2


@pytest.fixture(autouse=True)
def mock_get_data(monkeypatch):
   monkeypatch.setattr(day2, 'get_data', lambda *, day, year: '')

def test_part1(monkeypatch):
   d2 = day2.day2()
   # Test cases for part1 from the website
   monkeypatch.setattr(d2, 'data', '2x3x4')
   assert d2.part1() == 58
   monkeypatch.setattr(d2, 'data', '1x1x10')
   assert d2.part1() == 43

def test_part2(monkeypatch):
   d2 = day2.day2()
   # Test cases for part2 from the website
   monkeypatch.setattr(d2, 'data', '2x3x4')
   assert d2.part2() == 34
   monkeypatch.setattr(d2, 'data', '1x1x10')
   assert d2.part2() == 14