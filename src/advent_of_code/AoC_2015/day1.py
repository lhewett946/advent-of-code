from aocd import get_data

class day1:

   def __init__(self):
      self.data = get_data(day=1, year=2015)

   def part1(self):
      floor = 0
      for char in self.data:
         if char == '(': # move up one floor
            floor += 1
         elif char == ')': # move down one floor
            floor -= 1
      print("Final floor: ", floor)
      return floor