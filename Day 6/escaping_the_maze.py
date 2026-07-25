def at_goal():
    pass


def turn_left():
    pass


def right_is_clear():
    pass


def move():
    pass


def front_is_clear():
    pass


def wall_in_front():
    pass


# Solution
while not at_goal():
    if right_is_clear():
        turn_left()
        turn_left()
        turn_left()
    if front_is_clear():
        move()
    elif wall_in_front():
        if right_is_clear():
            turn_left()
            turn_left()
        turn_left()
