from aocd import get_data
from advent_of_code.shared.geometry import rectangular_prism

class day2:

   def __init__(self):
      self.data = get_data(day=2, year=2015)

   def parse_data(self):
      self.presents : list [rectangular_prism] = []
      # extract the dimensions of each present and create a rectangular prism object for each
      for line in self.data.splitlines():
         dimensions = line.split('x')
         self.presents.append(rectangular_prism(int(dimensions[0]), int(dimensions[1]), int(dimensions[2])))

   def part1(self):
      self.parse_data()
      paper_needed = 0
      for present in self.presents:
         paper_needed += present.calculate_surface_area() + present.find_smallest_side_area()
      print("Square feet of wrapping paper: ", paper_needed)
      return paper_needed

   def part2(self):
      self.parse_data()
      ribbon_needed = 0
      for present in self.presents:
         ribbon_needed += present.find_smallest_side_perimeter() + present.calculate_volume()
      print("Feet of ribbon needed: ", ribbon_needed)
      return ribbon_needed
         

         
