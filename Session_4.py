class Cat:

    def __init__(self, arms_length, legs_length, number_eyes, tail, fur, name):
        self.arms_length = arms_length
        self.legs_length = legs_length
        self.number_eyes = number_eyes
        self.tail = tail
        self.fur = fur
        self.name = name

    def describe(self):
        print(f'{self.name} has {self.arms_length} long arms, {self.legs_length} long legs, {self.number_eyes} eyes, with a tail: {self.tail}, and fur: {self.fur}.')

Pollie = Cat(3.5, 2.8, 2, True, True, 'Pollie')

Pollie.describe()