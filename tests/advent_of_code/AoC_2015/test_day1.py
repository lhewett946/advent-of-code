import pytest
from advent_of_code.AoC_2015 import day1


@pytest.fixture(autouse=True)
def mock_get_data(monkeypatch):
   monkeypatch.setattr(day1, 'get_data', lambda *, day, year: '')

def test_move():
   d1 = day1.day1()
   assert d1.move('(') == 1
   assert d1.move(')') == -1

def test_part1(monkeypatch):
   d1 = day1.day1()
   # Test cases for part1 from the website
   monkeypatch.setattr(d1, 'data', '(())')
   assert d1.part1() == 0
   monkeypatch.setattr(d1, 'data', '()()')
   assert d1.part1() == 0
   monkeypatch.setattr(d1, 'data', '(((')
   assert d1.part1() == 3
   monkeypatch.setattr(d1, 'data', '(()(()(')
   assert d1.part1() == 3
   monkeypatch.setattr(d1, 'data', '))(((((')
   assert d1.part1() == 3
   monkeypatch.setattr(d1, 'data', '())')
   assert d1.part1() == -1
   monkeypatch.setattr(d1, 'data', '))(')
   assert d1.part1() == -1
   monkeypatch.setattr(d1, 'data', ')))')
   assert d1.part1() == -3
   monkeypatch.setattr(d1, 'data', ')())())')
   assert d1.part1() == -3

def test_part2(monkeypatch):
   d1 = day1.day1()
   # Test cases for part2 from the website
   monkeypatch.setattr(d1, 'data', ')')
   assert d1.part2() == 1
   monkeypatch.setattr(d1, 'data', '()())')
   assert d1.part2() == 5