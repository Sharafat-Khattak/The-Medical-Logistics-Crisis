"""
=============================================================================
  MEDICAL LOGISTICS CRISIS — A* Search Agent
  Neo-Metropolis Earthquake Response Scenario
=============================================================================
  STUDENT CONFIGURATION (change these two variables to match your ID):
    ID_LAST_DIGIT : last digit of your Student ID  (0-9)
    ID_IS_EVEN    : True if your full ID is even, False if odd
=============================================================================
"""

        
ID_IS_EVEN    = False      

import heapq
import math


F_MAX    = 15 + 1 # my ID is 081 so 1         
T_EVENT  = 10 if ID_IS_EVEN else 8    

COLLAPSE_EDGE = ('C', 'G') if ID_IS_EVEN else ('A', 'C') # check for Collapsing Edge

print("=" * 62)
print("  MEDICAL LOGISTICS CRISIS — A* Search")
print("=" * 62)
print(f"  Initial Fuel (F_max)  : {F_MAX}")
print(f"  ID parity             : {'EVEN' if ID_IS_EVEN else 'ODD'}")
print(f"  Temporal Event        : Edge {COLLAPSE_EDGE[0]}→{COLLAPSE_EDGE[1]}"
      f" collapses at T ≥ {T_EVENT}")
print("=" * 62)

# Adjacency list
GRAPH = {
    'S': [('A', 2), ('B', 5)],
    'A': [('C', 3), ('G', 10)],
    'B': [('D', 2), ('E', 4)],   
    'C': [('G', 4), ('D', 1)],  
    'D': [('G', 6)],
    'E': [],                      
    'G': [],                      
}

REFUEL_NODE  = 'B'
SUPPLY_DEPOT = 'C'
GOAL_NODE    = 'G'
START_NODE   = 'S'


COORDS = {
    'S': (0, 0),
    'A': (2, 0),
    'B': (2, -3),
    'C': (5, 0),
    'D': (6, -2),
    'E': (2, -5),
    'G': (9, 0),
}

def euclidean(n1, n2):
    x1, y1 = COORDS[n1]
    x2, y2 = COORDS[n2]
    return math.hypot(x2 - x1, y2 - y1)

def heuristic(node, has_kit):
    if has_kit:
        return euclidean(node, GOAL_NODE)
    else:
        return euclidean(node, SUPPLY_DEPOT) + euclidean(SUPPLY_DEPOT, GOAL_NODE)


def edge_available(src, dst, current_time):
    """Return True if the edge src→dst is still passable at current_time."""
    if (src, dst) == COLLAPSE_EDGE and current_time >= T_EVENT:
        return False
    return True


def astar():
   

    # initial state
    init_node        = START_NODE
    init_has_kit     = False
    init_refuelled   = False
    init_fuel        = F_MAX
    init_time        = 0
    init_path        = [START_NODE]

    h0 = heuristic(init_node, init_has_kit)
    heap = [(h0, 0, init_node, init_has_kit, init_refuelled,
             init_fuel, init_time, init_path)]

    visited = {}

    nodes_expanded = 0

    while heap:
        f, g, node, has_kit, refuelled, fuel, time, path = heapq.heappop(heap)

        nodes_expanded += 1

        if node == GOAL_NODE and has_kit:
            return {
                'path'           : path,
                'time'           : time,
                'fuel_remaining' : fuel,
                'nodes_expanded' : nodes_expanded,
                'found'          : True,
            }

        state_key = (node, has_kit, refuelled)
        if state_key in visited and visited[state_key] <= g:
            continue
        visited[state_key] = g

        for neighbour, cost in GRAPH.get(node, []):

            if not edge_available(node, neighbour, time):
                print(f"  [BLOCKED] Edge {node}→{neighbour} collapsed "
                      f"(T={time} ≥ {T_EVENT}). Skipping.")
                continue

            # Fuel check
            new_fuel = fuel - cost
            if new_fuel < 0:
                print(f"  [FUEL OUT] Cannot travel {node}→{neighbour} "
                      f"(need {cost}, have {fuel}). Skipping.")
                continue

            new_time       = time + cost
            new_has_kit    = has_kit or (neighbour == SUPPLY_DEPOT)
            new_refuelled  = refuelled

            if neighbour == REFUEL_NODE and not refuelled:
                new_fuel      = F_MAX
                new_refuelled = True
                print(f"  [REFUEL] Reached B at T={new_time}. "
                      f"Fuel reset to {F_MAX}.")

            new_g    = new_time          
            new_h    = heuristic(neighbour, new_has_kit)
            new_f    = new_g + new_h
            new_path = path + [neighbour]

            heapq.heappush(heap, (new_f, new_g, neighbour,
                                  new_has_kit, new_refuelled,
                                  new_fuel, new_time, new_path))

   
    return {'found': False, 'nodes_expanded': nodes_expanded}



result = astar()

print()
print("─" * 62)
if result['found']:
    path_str = ' → '.join(result['path'])
    print(f"  Final Path       : {path_str}")
    print(f"  Total Time Taken : T = {result['time']} units")
    print(f"  Remaining Fuel   : F = {result['fuel_remaining']} units")
    print(f"  Search Tree Size : {result['nodes_expanded']} nodes expanded")
else:
    print("  MISSION FAILED — No valid path found!")
    print(f" Search Tree Size : {result['nodes_expanded']} nodes expanded")
print("─" * 62)

