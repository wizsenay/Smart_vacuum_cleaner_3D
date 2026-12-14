from ursina import *
from environment import Environment
from agent import VacuumAgent
from perception import Perception
from decision_making import DecisionMaker
from evaluation import PerformanceEvaluator

# ==================================
# INITIALIZATION
# ==================================

app = Ursina()

window.title = 'Smart Autonomous Vacuum Cleaner - 3D'
window.fps_counter.enabled = True

# ==================================
# COLORS
# ==================================

floor_color = color.rgba32(190, 170, 135, 255)
wall_color = color.rgba32(235, 230, 215, 255)

room_colors = [
    color.rgba32(205, 190, 165, 255),
    color.rgba32(190, 205, 190, 255),
    color.rgba32(190, 200, 220, 255)
]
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
# ROOM FLOOR DECORATIONS
# ==================================

# Three subtle floor areas
room_floor_1 = Entity(
    model='plane',
    color=room_colors[0],
    scale=(9.5, 1, 19),
    position=(-10, 0.012, 0)
)

room_floor_2 = Entity(
    model='plane',
    color=room_colors[1],
    scale=(9.5, 1, 19),
    position=(0, 0.012, 0)
)

room_floor_3 = Entity(
    model='plane',
    color=room_colors[2],
    scale=(9.5, 1, 19),
    position=(10, 0.012, 0)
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
for z in [5, -5]:

    create_wall(
        (-4.5, WALL_HEIGHT / 2, z),
        (WALL_THICKNESS, WALL_HEIGHT, 8)
    )


# Second divider: Room 2 and Room 3
for z in [5, -5]:

    create_wall(
        (5.5, WALL_HEIGHT / 2, z),
        (WALL_THICKNESS, WALL_HEIGHT, 8)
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
    size=Vec3(0.9, 0.7, 0.9)
)


# ==================================
# ROBOT VISUAL DESIGN
# ==================================

# Outer silver rim
outer_rim = Entity(
    parent=robot,
    model='sphere',
    color=color.rgba32(170, 180, 195, 255),
    scale=(1.45, 0.22, 1.45),
    position=(0, 0.30, 0)
)

# Main dark body
body = Entity(
    parent=robot,
    model='sphere',
    color=color.rgba32(25, 35, 55, 255),
    scale=(1.35, 0.30, 1.35),
    position=(0, 0.36, 0)
)

# Blue top panel
top_panel = Entity(
    parent=robot,
    model='sphere',
    color=color.rgba32(25, 120, 220, 255),
    scale=(0.85, 0.10, 0.85),
    position=(0, 0.51, 0)
)

# Navigation sensor
sensor = Entity(
    parent=robot,
    model='sphere',
    color=color.rgba32(255, 145, 20, 255),
    scale=(0.25, 0.16, 0.25),
    position=(0, 0.61, 0)
)

# Left wheel
left_wheel = Entity(
    parent=robot,
    model='cube',
    color=color.rgba32(15, 15, 20, 255),
    scale=(0.20, 0.25, 0.70),
    position=(-0.65, 0.15, 0)
)

# Right wheel
right_wheel = Entity(
    parent=robot,
    model='cube',
    color=color.rgba32(15, 15, 20, 255),
    scale=(0.20, 0.25, 0.70),
    position=(0.65, 0.15, 0)
)

# Front bumper
front_bumper = Entity(
    parent=robot,
    model='cube',
    color=color.rgba32(190, 205, 220, 255),
    scale=(0.90, 0.12, 0.15),
    position=(0, 0.25, 0.70)
)

# Left LED
left_led = Entity(
    parent=robot,
    model='sphere',
    color=color.rgba32(0, 220, 255, 255),
    scale=0.08,
    position=(-0.35, 0.52, 0.35)
)

# Right LED
right_led = Entity(
    parent=robot,
    model='sphere',
    color=color.rgba32(0, 220, 255, 255),
    scale=0.08,
    position=(0.35, 0.52, 0.35)
)

# Cleaning brush
cleaning_brush = Entity(
    parent=robot,
    model='sphere',
    color=color.rgba32(255, 210, 0, 255),
    scale=(0.45, 0.06, 0.45),
    position=(0, 0.12, 0)
)



# ==================================
# CAMERA
# ==================================

EditorCamera(
    position=(0, 22, -28),
    rotation=(35, 0, 0)
)


# ==================================
# AI INITIALIZATION
# ==================================

environment = Environment()

ai_robot = VacuumAgent(environment.robot_start)

ai_robot.total_dirt = len(environment.dirt_locations)

perception = Perception(environment)

decision_maker = DecisionMaker(environment)

evaluator = PerformanceEvaluator(
    ai_robot,
    environment
)

print("AI initialized successfully!")
print("House dimensions:", environment.rows, "x", environment.cols)
print("Starting position:", ai_robot.get_position())
print("Initial dirt locations:", len(environment.dirt_locations))
print("Initial battery:", ai_robot.battery)

# ==================================
# GRID TO 3D COORDINATE CONVERSION
# ==================================

def grid_to_world(position):

    row, col = position

    x = col - (environment.cols - 1) / 2
    z = (environment.rows - 1) / 2 - row

    return Vec3(x, 0, z)

# Place the 3D robot at the AI starting position

robot.position = grid_to_world(ai_robot.get_position())

# ==================================
# 3D DIRT GENERATION
# ==================================

dirt_entities = {}

for dirt_position in environment.dirt_locations:

    world_position = grid_to_world(dirt_position)

    dirt = Entity(
        model='sphere',
        color=color.rgba32(139, 69, 19, 255),
        scale=0.25,
        position=world_position + Vec3(0, 0.15, 0)
    )

    dirt_entities[dirt_position] = dirt

print("3D dirt objects created:", len(dirt_entities))

# ==================================
# FIRST AI DECISION TEST
# ==================================

action, target, selected_path = decision_maker.choose_next_action(ai_robot)

print("\n===== AI DECISION TEST =====")
print("Action:", action)
print("Selected target:", target)
print("Calculated path:", selected_path)
print("Path length:", len(selected_path))



# ==================================
# AUTONOMOUS CLEANING SYSTEM
# ==================================

import time as pytime

ROBOT_SPEED = 2.5

# Track the current AI task
current_action = action
current_target = target
current_path = selected_path

path_index = 1
path_entities = []

autonomous_running = True
is_charging = False

charge_timer = 0

# Track execution time
simulation_start_time = pytime.time()


# ==================================
# PATH VISUALIZATION
# ==================================

def clear_path_markers():

    for marker in path_entities:
        destroy(marker)

    path_entities.clear()


def draw_path(path):

    clear_path_markers()

    for position in path:

        world_position = grid_to_world(position)

        marker = Entity(
            model='sphere',
            color=color.rgba32(0, 150, 255, 180),
            scale=0.18,
            position=world_position + Vec3(0, 0.08, 0)
        )

        path_entities.append(marker)


# ==================================
# FINISH SIMULATION
# ==================================

def finish_simulation():

    global autonomous_running

    autonomous_running = False
    clear_path_markers()

    elapsed = pytime.time() - simulation_start_time

    progress = (
        len(ai_robot.cleaned_cells) / ai_robot.total_dirt
    ) * 100

    print("\n================================")
    print("      CLEANING COMPLETED!")
    print("================================")

    print("Cleaning progress:", round(progress, 2), "%")
    print("Cleaned dirt:", len(ai_robot.cleaned_cells))
    print("Remaining dirt:", len(environment.dirt_locations))
    print("Movement count:", ai_robot.movement_count)
    print("Battery consumed:", ai_robot.total_battery_used)
    print("Charging sessions:", ai_robot.charging_count)
    print("Elapsed time:", round(elapsed, 2), "seconds")

    ai_robot.state = ai_robot.COMPLETED


# ==================================
# HANDLE COMPLETED ACTION
# ==================================

def complete_current_action():

    global autonomous_running

    if current_action == "CLEAN":

        print("\nDirt reached:", current_target)

        # Clean the dirt in the AI environment
        ai_robot.clean(environment)

        # Remove its 3D representation
        if current_target in dirt_entities:

            destroy(dirt_entities[current_target])
            del dirt_entities[current_target]

        print("Dirt removed from 3D environment!")

    elif current_action == "RETURN":

        print("\nRobot returned to charging station!")


# ==================================
# SELECT NEXT AI ACTION
# ==================================

def choose_next_action():

    global current_action
    global current_target
    global current_path
    global path_index
    global is_charging
    global autonomous_running

    if not autonomous_running:
        return

    # Ask the AI what to do next
    current_action, current_target, current_path = (
        decision_maker.choose_next_action(ai_robot)
    )

    print("\n===== NEW AI DECISION =====")
    print("Action:", current_action)
    print("Target:", current_target)

    path_index = 1

    if current_action == "COMPLETE":

        finish_simulation()
        return

    if current_action == "CHARGE":

        clear_path_markers()

        if ai_robot.battery >= 100:

            print("No affordable reachable dirt target.")
            autonomous_running = False
            return

        is_charging = True
        ai_robot.state = ai_robot.CHARGING

        print("Robot is charging...")
        return

    is_charging = False

    if current_action == "CLEAN":
        ai_robot.state = ai_robot.CLEANING

    elif current_action == "RETURN":
        ai_robot.state = ai_robot.RETURNING

    draw_path(current_path)

    print("Calculated path:", current_path)


# ==================================
# INITIALIZE AUTONOMOUS SYSTEM
# ==================================

draw_path(current_path)


# ==================================
# ROBOT UPDATE LOOP
# ==================================

def update():

    global path_index
    global is_charging
    global charge_timer
    global autonomous_running

    if not autonomous_running:
        return

    # --------------------------------
    # CHARGING
    # --------------------------------

    if is_charging:

        charge_timer += time.dt

        if charge_timer >= 0.1:

            charge_timer = 0

            ai_robot.charge()

            if ai_robot.battery >= 100:

                print("Battery fully charged!")

                is_charging = False

                choose_next_action()

        return

    # --------------------------------
    # MOVEMENT
    # --------------------------------

    if path_index >= len(current_path):
        return

    next_position = current_path[path_index]

    target_position = grid_to_world(next_position)

    direction = target_position - robot.position

    distance = direction.length()

    step_distance = ROBOT_SPEED * time.dt

    if distance <= step_distance:

        # Reach the waypoint
        robot.position = target_position

        # Update AI position and battery once
        ai_robot.move_to(next_position)

        print(
            "Position:", next_position,
            "| Battery:", ai_robot.battery
        )

        path_index += 1

        # Check whether the current path is finished
        if path_index >= len(current_path):

            complete_current_action()

            choose_next_action()

    else:

        # Smooth movement toward the next waypoint
        movement = direction.normalized() * step_distance

        robot.position += movement

        # Physical collision protection
        if robot.intersects().hit:

            robot.position -= movement

            print("Obstacle detected! Movement stopped.")

            #global autonomous_running
            autonomous_running = False

"""
# ==================================
# AI PATH VISUALIZATION
# ==================================

#path_entities = []

#for position in selected_path:

#    world_position = grid_to_world(position)

#   marker = Entity(
#        model='sphere',
#        color=color.rgba32(0, 150, 255, 180),
#        scale=0.18,
#        position=world_position + Vec3(0, 0.08, 0)
#    )

#    path_entities.append(marker)

#print("Path markers created:", len(path_entities))


# ==================================
# ROBOT MOVEMENT
# ==================================

#ROBOT_SPEED = 5

#def update():
#    movement = Vec3(0, 0, 0)

#    if held_keys['w']:
#        movement.z += 1

#    if held_keys['s']:
#        movement.z -= 1

#    if held_keys['a']:
#        movement.x -= 1

#    if held_keys['d']:
#        movement.x += 1

#    if movement.length() > 0:
        
#        movement = movement.normalized()

#        step = movement * ROBOT_SPEED * time.dt

        # Move horizontally and check collision
 #       robot.x += step.x

  #      if robot.intersects().hit:
   #         robot.x -= step.x

        # Move vertically on the floor and check collision
#       robot.z += step.z

#        if robot.intersects().hit:
#            robot.z -= step.z



# ==================================
# AUTONOMOUS ROBOT MOVEMENT
# ==================================

ROBOT_SPEED = 2.5

# The first path position is the robot's current position.
path_index = 1

autonomous_running = len(selected_path) > 1


def update():

    global path_index, autonomous_running

    if not autonomous_running:
        return

    # Get the next grid position
    next_position = selected_path[path_index]

    # Convert it to a 3D world position
    target_position = grid_to_world(next_position)

    # Calculate direction and distance
    direction = target_position - robot.position
    distance = direction.length()

    # Calculate movement for this frame
    step_distance = ROBOT_SPEED * time.dt

    if distance <= step_distance:

        # Reach the waypoint exactly
        robot.position = target_position

        # Update the AI agent only once per waypoint
        ai_robot.move_to(next_position)

        print("Robot reached:", next_position)
        print("Battery:", ai_robot.battery)

        path_index += 1

        # Check whether the target has been reached
        if path_index >= len(selected_path):

            autonomous_running = False

            print("\n===== MOVEMENT COMPLETED =====")
            print("Target reached:", ai_robot.get_position())
            print("Remaining battery:", ai_robot.battery)
            print("Total movements:", ai_robot.movement_count)

    else:

        # Move smoothly toward the next waypoint
        movement = direction.normalized() * step_distance

        robot.position += movement

        # Check physical collision
        if robot.intersects().hit:

            robot.position -= movement
            autonomous_running = False

            print("Movement stopped: obstacle detected!")

"""
# ==================================
# RUN
# ==================================

app.run()
