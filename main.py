
from ursina import *

# ==================================
# INITIALIZATION
# ==================================

app = Ursina()

window.title = 'Smart Autonomous Vacuum Cleaner - 3D'
window.fps_counter.enabled = True

# ==================================
# COLORS
# ==================================

floor_color = color.rgba32(100, 100, 100, 255)
wall_color = color.rgba32(150, 150, 150, 255)

# ==================================
# HOUSE DIMENSIONS
# ==================================

HOUSE_WIDTH = 30
HOUSE_LENGTH = 20
WALL_HEIGHT = 3
WALL_THICKNESS = 0.3

# ==================================
# FLOOR
# ==================================

floor = Entity(
    model='plane',
    color=floor_color,
    scale=(HOUSE_WIDTH, 1, HOUSE_LENGTH),
    position=(0, 0, 0),
    #collider='box'
)

# ==================================
# WALL CREATION FUNCTION
# ==================================

def create_wall(position, scale):

    return Entity(
        model='cube',
        color=wall_color,
        position=position,
        scale=scale,
        collider='box'
    )


# ==================================
# OUTER WALLS
# ==================================

# Back wall
create_wall(
    (0, WALL_HEIGHT / 2, 10),
    (HOUSE_WIDTH, WALL_HEIGHT, WALL_THICKNESS)
)

# Front wall
create_wall(
    (0, WALL_HEIGHT / 2, -10),
    (HOUSE_WIDTH, WALL_HEIGHT, WALL_THICKNESS)
)

# Left wall
create_wall(
    (-15, WALL_HEIGHT / 2, 0),
    (WALL_THICKNESS, WALL_HEIGHT, HOUSE_LENGTH)
)

# Right wall
create_wall(
    (15, WALL_HEIGHT / 2, 0),
    (WALL_THICKNESS, WALL_HEIGHT, HOUSE_LENGTH)
)


# ==================================
# INTERIOR WALLS
# ==================================

# Doorway width
DOOR_WIDTH = 3

# First divider: Room 1 and Room 2
for z in [-5.75, 5.75]:

    create_wall(
        (-5, WALL_HEIGHT / 2, z),
        (WALL_THICKNESS, WALL_HEIGHT, 8.5)
    )


# Second divider: Room 2 and Room 3
for z in [-5.75, 5.75]:

    create_wall(
        (5, WALL_HEIGHT / 2, z),
        (WALL_THICKNESS, WALL_HEIGHT, 8.5)
    )


# ==================================
# VACUUM CLEANER ROBOT
# ==================================

# Main robot controller
robot = Entity(
    position=(0, 0, 0)
)

robot.collider = BoxCollider(
    robot,
    center=Vec3(0, 0.3, 0),
    size=Vec3(1.4, 0.7, 1.4)
)

# Main circular body
body = Entity(
    parent=robot,
    model='cylinder',
    color=color.rgba32(30, 144, 255, 255),
    scale=(1.4, 0.35, 1.4),
    position=(0, 0.35, 0)
)

# Top sensor
sensor = Entity(
    parent=robot,
    model='sphere',
    color=color.rgba32(255, 165, 0, 255),
    scale=(0.3, 0.18, 0.3),
    position=(0, 0.57, 0)
)

# Left wheel
left_wheel = Entity(
    parent=robot,
    model='cube',
    color=color.black,
    scale=(0.2, 0.25, 0.7),
    position=(-0.65, 0.15, 0)
)

# Right wheel
right_wheel = Entity(
    parent=robot,
    model='cube',
    color=color.black,
    scale=(0.2, 0.25, 0.7),
    position=(0.65, 0.15, 0)
)

# Front bumper
front_bumper = Entity(
    parent=robot,
    model='cube',
    color=color.rgba32(220, 220, 220, 255),
    scale=(0.9, 0.12, 0.15),
    position=(0, 0.25, 0.7)
)

# Cleaning brush
cleaning_brush = Entity(
    parent=robot,
    model='cylinder',
    color=color.yellow,
    scale=(0.5, 0.04, 0.5),
    position=(0, 0.16, 0)
)


# ==================================
# CAMERA
# ==================================

EditorCamera(
    position=(0, 22, -28),
    rotation=(35, 0, 0)
)



# ==================================
# ROBOT MOVEMENT
# ==================================

ROBOT_SPEED = 5

def update():
    movement = Vec3(0, 0, 0)

    if held_keys['w']:
        movement.z += 1

    if held_keys['s']:
        movement.z -= 1

    if held_keys['a']:
        movement.x -= 1

    if held_keys['d']:
        movement.x += 1

    if movement.length() > 0:
        
        movement = movement.normalized()

        step = movement * ROBOT_SPEED * time.dt

        # Move horizontally and check collision
        robot.x += step.x

        if robot.intersects().hit:
            robot.x -= step.x

        # Move vertically on the floor and check collision
        robot.z += step.z

        if robot.intersects().hit:
            robot.z -= step.z

# ==================================
# RUN
# ==================================

app.run()
