from aocd import get_data

class day1:

   def __init__(self):
      self.data = get_data(day=1, year=2015)

   def move(self, char):
      if char == '(': # move up one floor
         return 1
      elif char == ')': # move down one floor
         return -1

   def part1(self):
      floor = 0
      for char in self.data:
         floor += self.move(char)
      print("Final floor: ", floor)
      return floor

   def part2(self):
      floor = 0
      index = 0
      for char in self.data:
         floor += self.move(char)
         index += 1
         if floor < 0:
            print("Basement entered at position: ", index)
            break
      return index
