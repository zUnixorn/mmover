from argparse import ArgumentParser
from enum import Enum
from time import sleep
from .mmover import Circle, Dvd, Random

class Pattern(Enum):
    circle = 'circle'
    dvd = 'dvd'
    random = 'random'

    def __str__(self):
        return self.value

def main():
    # TODO put this into a class or smth
    # TODO invert speed arg
    # TODO make ticks roughly the same
    parser = ArgumentParser(
        prog='mmover',
        description='Let the mouse move in patterns!'
    )
    parser.add_argument("-p", "--pattern", type=Pattern, default=Pattern.random, choices=list(Pattern), help="pattern that the movement follows")
    parser.add_argument("-s", "--speed", type=int, default=2.5, help="speed at which the mouse moves")

    args = parser.parse_args()

    match args.pattern:
        case Pattern.circle:
            pattern = Circle()
        case Pattern.random:
            pattern = Random()
        case Pattern.dvd:
            pattern = Dvd()

    while not pattern.tick():
        sleep(args.speed / 1000)
