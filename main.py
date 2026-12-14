from ursina import *
from environment import Environment, EMPTY
from agent import VacuumAgent
from perception import Perception
from decision_making import DecisionMaker
from evaluation import PerformanceEvaluator

# ==================================
# INITIALIZATION
# ==================================

app = Ursina()

Sky(
    color=color.rgb32(135, 206, 235)
)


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
    position=(0, 25, -30),
    rotation=(40, 0, 0)
)


# ==================================
# LIGHTING
# ==================================

AmbientLight(
    color=color.rgba32(110, 110, 125, 255)
)

sun = DirectionalLight(
    rotation=(45, -45, 45),
    color=color.rgba32(200, 195, 180, 255)
)

sun.shadows = True
sun.shadow_map_resolution = Vec2(2048, 2048)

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
# STATIC OBSTACLES / FURNITURE
# ==================================

static_obstacle_entities = {}


def obstacle_grid_to_world(position):

    row, col = position

    x = col - (environment.cols - 1) / 2
    z = (environment.rows - 1) / 2 - row

    return Vec3(x, 0, z)


def find_free_cell(preferred_position, room_columns):

    preferred_row, preferred_col = preferred_position

    available_cells = []

    for row in range(2, environment.rows - 2):
        for col in room_columns:

            position = (row, col)

            if (
                environment.grid[row][col] == EMPTY
                and position != environment.robot_start
                and position != environment.charging_station
            ):
                available_cells.append(position)

    if not available_cells:
        return None

    return min(
        available_cells,
        key=lambda position:
            abs(position[0] - preferred_row)
            + abs(position[1] - preferred_col)
    )


def create_table(position):

    world_position = obstacle_grid_to_world(position)

    # Main table controller and collision area
    table = Entity(
        position=world_position
    )

    table.collider = BoxCollider(
        table,
        center=Vec3(0, 0.4, 0),
        size=Vec3(0.9, 0.8, 0.9)
    )

    # Tabletop
    Entity(
        parent=table,
        model='cube',
        color=color.rgba32(115, 75, 45, 255),
        scale=(0.9, 0.15, 0.9),
        position=(0, 0.7, 0)
    )

    # Four table legs
    for x in [-0.32, 0.32]:
        for z in [-0.32, 0.32]:

            Entity(
                parent=table,
                model='cube',
                color=color.rgba32(80, 55, 35, 255),
                scale=(0.12, 0.65, 0.12),
                position=(x, 0.325, z)
            )

    return table


# One furniture object in each room
furniture_locations = [
    ((5, 5), range(2, 10)),
    ((5, 15), range(11, 20)),
    ((5, 25), range(21, 29))
]

for preferred_position, room_columns in furniture_locations:

    obstacle_position = find_free_cell(
        preferred_position,
        room_columns
    )

    if obstacle_position is None:
        print("No available furniture position!")
        continue

    row, col = obstacle_position

    # Register the obstacle in the AI environment
    environment.add_wall(row, col)

    # Create its 3D representation
    furniture = create_table(obstacle_position)

    static_obstacle_entities[obstacle_position] = furniture

    print("Static obstacle created:", obstacle_position)


print(
    "Total static obstacles:",
    len(static_obstacle_entities)
)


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

# ==================================
# RUN
# ==================================

app.run()
