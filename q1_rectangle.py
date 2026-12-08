def rectangle(length ,breadth):
    area=length*breadth
    perimeter=2*(length+breadth)
    return area,perimeter
print(rectangle(5,3))
area,perimeter = rectangle(10 ,4)
print(area,perimeter)
