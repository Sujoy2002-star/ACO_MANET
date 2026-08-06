from route_learning import RouteLearning

learning = RouteLearning()

learning.reward([0, 5, 8, 19])
learning.reward([0, 5, 8, 19])

learning.reward([0, 3, 7, 19])

learning.penalty([0, 2, 6, 19])

learning.print_history()

print()

print("Best Learned Route")

print(learning.best_route())