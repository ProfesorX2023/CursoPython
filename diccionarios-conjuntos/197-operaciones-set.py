python = {"Ana","Luis","Marta","Óscar"}
robotica = {"Luis","Óscar","Julia"}

print("En algún curso: ", python.union(robotica))
print("En los dos", python.intersection(robotica))
print("Solo Python", python.difference(robotica))
print("solo en uno", python.symmetric_difference(robotica))